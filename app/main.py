from unittest import result

from fastapi import FastAPI
from pydantic import BaseModel
from streamlit.starlette import App
from src.ensemble_voter import EnsembleVoter

app = FastAPI(
    title="SMS Phishing Dedektörü API",
    description="Yapay Zeka Destekli SMS Sınıflandırma Servisi",
    version="1.0.0"
)

print("Initializing Ensemble Voter (Regex + ML + DL)...")
voter = EnsembleVoter()

class SMSRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"message": "SMS Phishing Dedektörü API'ye hoş geldiniz! /predict endpoint'ini kullanarak SMS'lerinizi analiz edin."}


@app.post("/predict")
def predict_sms(request: SMSRequest):
    """SMS mesajını alır, Ensemble Voter ile analiz eder ve sonucu döner."""
    result = voter.analyze_message(request.message)
    return result