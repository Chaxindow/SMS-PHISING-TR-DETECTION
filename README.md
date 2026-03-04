# AI-Powered SMS Phishing Detector (Yapay Zeka Destekli SMS Oltalama Dedektörü)

Bu proje, kullanıcılara gelen şüpheli SMS mesajlarını (kargo teslimatı, icra takibi, banka blokesi vb.) analiz ederek dolandırıcılık (phishing) ihtimalini hesaplayan uçtan uca (End-to-End) bir yapay zeka sistemidir.

Proje, güvenirliği artırmak için tek bir modele bağlı kalmaz; Kural Tabanlı, İstatistiksel Makine Öğrenmesi ve Derin Öğrenme algoritmalarından oluşan 3 farklı "Jüri"nin oylarını birleştiren bir Ensemble (Kolektif) mimari kullanır.

## Mimari ve Kullanılan Teknolojiler

[Image of Ensemble Learning System Architecture Diagram for Text Classification]

Sistem arka planda 3 farklı motorun ağırlıklı oylaması (Weighted Soft Voting) ile çalışır:

- **Jüri 1 (Regex Engine):** `bit.ly`, `.xyz` gibi şüpheli linkleri ve "icra", "ceza" gibi aciliyet bildiren kelimeleri yakalayan kural tabanlı motor.
- **Jüri 2 (ML Ensemble):** Metinleri TF-IDF ile vektörize eden ve XGBoost + Naive Bayes algoritmalarının birleşimiyle çalışan geleneksel makine öğrenmesi modeli.
- **Jüri 3 (Deep Learning):** Türkçe dilinin bağlamını ve anlamsal bütünlüğünü anlamak için özel olarak eğitilmiş (Fine-tuned) Turkish BERT (`dbmdz/bert-base-turkish-uncased`) modeli.

**Altyapı:**

- **Backend:** FastAPI (Yapay zeka modellerini dışarıya açan REST API sunucusu)
- **Frontend:** Streamlit (Kullanıcı dostu, interaktif web arayüzü)

---

## Proje Klasör Yapısı

```text
yz-sms-phising-detection/
│
├── app/
│   ├── main.py            # FastAPI sunucu kodları
│   └── ui.py              # Streamlit web arayüzü kodları
│
├── data/                  # Ham ve işlenmiş veri setleri (Git'e dahil değil)
├── models/                # Eğitilmiş .pkl ve BERT model dosyaları (Git'e dahil değil)
├── src/                   # Yapay zeka ve veri işleme kaynak kodları
│   ├── data_prep.py       # Veri temizleme betikleri
|   |── dl.engine.py       # Jüri 3 (bert model) ile colabda eğitilen kodlar
│   ├── regex_engine.py    # Jüri 1 (Kural tabanlı) kodları
│   ├── ml_engine.py       # Jüri 2 (Makine öğrenmesi) eğitim kodları
│   └── ensemble_voter.py  # 3 jüriyi birleştiren Ana Konsey
│
├── .gitignore             # Git'e yüklenmeyecek dosyaların listesi
└── README.md              # Proje dökümantasyonu
```

Çalıştırma
uvicorn app.main:app --reload
streamlit run app/ui.py
