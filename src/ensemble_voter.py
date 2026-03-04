import joblib
import torch
import pandas as pd
import re
from transformers import AutoTokenizer, AutoModelForSequenceClassification

from src.regex_engine import RegexEngine

class EnsembleVoter:
    """
    Ensemble voter for SMS phishing detection. (Regex, ML, Deep Learning)
    """
    def __init__(self):

        # Regex-based model (Jury 1)
        self.jury1_regex = RegexEngine()

        # Machine Learning model (Jury 2)
        self.jury2_ml_vectorizer = joblib.load("./models/tfidf_vectorizer.pkl")
        self.jury2_ml_model = joblib.load("./models/jury2_ensemble.pkl")

        # Deep Learning model (Jury 3)
        bert_path = "./models/jury3_bert_model"
        self.jury3_dl_tokenizer = AutoTokenizer.from_pretrained(bert_path)
        self.jury3_dl_model = AutoModelForSequenceClassification.from_pretrained(bert_path)

        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.jury3_dl_model.to(self.device)
        self.jury3_dl_model.eval()

        self.w1 = 0.20  
        self.w2 = 0.30  
        self.w3 = 0.50  

    def clean_text_for_j2_ml(self, text):
        """Jüri 2'nin istediği maskeli formata çevirme"""
        text = text.replace('I', 'ı').replace('İ', 'i').lower()
        text = re.sub(r'http\S+|www.\S+|bit.ly\S+|\S+\.xyz|t\.co\S+|cutt\.ly\S+', ' url_mask ', text)
        text = re.sub(r'\d+', ' number_mask ', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def analyze_message(self, message):
        # 1. Jüri 1'in Kararı (Kural)
        score1 = self.jury1_regex.predict_proba(message)
        
        # 2. Jüri 2'nin Kararı (ML)
        cleaned_msg = self.clean_text_for_j2_ml(message)
        vec = self.jury2_ml_vectorizer.transform([cleaned_msg])
        score2 = self.jury2_ml_model.predict_proba(vec)[0][1]
        
        # 3. Jüri 3'ün Kararı (BERT)
        inputs = self.jury3_dl_tokenizer(message, return_tensors="pt", truncation=True, padding=True, max_length=128).to(self.device)
        with torch.no_grad():
            outputs = self.jury3_dl_model(**inputs)
            probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
            score3 = probs[0][1].item()
            
        # 4. Final Oylaması (Weighted Average)
        final_score = (self.w1 * score1) + (self.w2 * score2) + (self.w3 * score3)
        
        # İstisna: Eğer Regex %90 üzeri eminse, cezayı direkt kes! (Override)
        if score1 >= 0.9:
            final_score = max(final_score, 0.95)
            
        is_phishing = True if final_score >= 0.50 else False
        
        return {
            "Mesaj": message,
            "Jüri_1_(Regex)": f"%{score1*100:.1f}",
            "Jüri_2_(ML)": f"%{score2*100:.1f}",
            "Jüri_3_(BERT)": f"%{score3*100:.1f}",
            "FİNAL_SKOR": f"%{final_score*100:.1f}",
            "Dolandırıcı_Mı": "EVET" if is_phishing else "HAYIR"
        }