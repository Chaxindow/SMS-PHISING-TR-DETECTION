# IMPORTANT THESE CODES ARE RAN ON COLAB 

# !pip install transformers[torch] accelerate -U
import pandas as pd
import torch
import shutil
from sklearn.model_selection import train_test_split
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments

df = pd.read_csv("/content/sample_data/cleaned_phishing_dataset.csv")
df = df.dropna(subset=["cleaned_message"])

X = df['cleaned_message'].tolist()
y = df['label'].tolist()

# Split data %80 training - %20 testing
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

model_name = "dbmdz/bert-base-turkish-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)

X_train_encodings = tokenizer(X_train, truncation=True, padding=True, max_length=128)
X_val_encodings = tokenizer(X_val, truncation=True, padding=True, max_length=128)

class PhishingDataset(torch.utils.data.Dataset):
  def __init__(self, encodings, labels):
    self.encodings = encodings
    self.labels = labels
  def __getitem__(self, idx):
    item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
    item['labels'] = torch.tensor(self.labels[idx])
    return item
  def __len__(self):
    return len(self.labels)
  

train_dataset = PhishingDataset(X_train_encodings, y_train)
val_dataset = PhishingDataset(X_val_encodings, y_val)


print("4. Downloading pre-trained Turkish BERT model...")
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)


print("5. GPU Training started! Please wait...")
training_args = TrainingArguments(
    output_dir='./results',
    num_train_epochs=3,              # Number of training epochs
    per_device_train_batch_size=16,  # Batch size per GPU for training
    per_device_eval_batch_size=32,   # Batch size per GPU for evaluation
    eval_strategy="epoch",
    save_strategy="epoch",
    logging_dir='./logs',
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
)


trainer.train()
print("\n6. Training complete! Saving and zipping the model...")
model.save_pretrained("./jury3_bert_model")
tokenizer.save_pretrained("./jury3_bert_model")

# Create a zip archive for easy download
shutil.make_archive("jury3_bert_model", 'zip', "./jury3_bert_model")

print("\nSUCCESS! 'jury3_bert_model.zip' is ready in the left file panel.")
print("Please download this .zip file to your local machine.")




"""
import torch
import pandas as pd
from transformers import AutoTokenizer, AutoModelForSequenceClassification

print("1. Loading trained Jury 3 (BERT) model from disk...")
model_path = "./jury3_bert_model"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)

# Move model to GPU if available for ultra-fast prediction
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)
model.eval() # Set model to evaluation (test) mode

print("2. Preparing test messages...")
X_test_samples = [
    "Kargonuz teslim edilemedi. Adres guncellemek icin acil tiklayin: bit.ly/kargo-onay",
    "Yarın akşamki toplantıya katılabilecek misin, notları getirmeyi unutma.",
    "Sayın müşterimiz, hesabınıza bloke konulmuştur. Kaldırmak için arayın: 0850 484 12 34",
    "Annemleri yemeğe bekliyoruz, gelirken 2 ekmek alır mısın?",
    "Hakkınızda icra takibi başlatıldı. Dosyanızı görüntülemek için: e-devlet-sorgu.xyz"
]

predictions = []
probabilities = []

print("3. Running inference (Predicting)...\n")
for msg in X_test_samples:
    # 3.1 Tokenize the input message
    inputs = tokenizer(msg, return_tensors="pt", truncation=True, padding=True, max_length=128).to(device)

    # 3.2 Pass through the model (no gradient calculation needed for testing)
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits

        # 3.3 Convert raw logits to percentages using Softmax
        probs = torch.nn.functional.softmax(logits, dim=-1)

        # Get probability of Class 1 (Phishing)
        phishing_prob = probs[0][1].item()
        # Get the final decision (0 or 1)
        pred_label = torch.argmax(logits, dim=-1).item()

        predictions.append(pred_label)
        probabilities.append(phishing_prob)

# 4. Display Results beautifully
results_df = pd.DataFrame({
    "Original Message (X)": X_test_samples,
    "Prediction (y)": predictions,
    "Phishing Score": [f"%{p * 100:.2f}" for p in probabilities]
})

display(results_df) 
"""