from turtle import ycor

import pandas as pd 
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import VotingClassifier
from xgboost import XGBClassifier


def train_and_save_ml_models():
    """
        Trains an enseble of Machine Learning models (XGBoost and Naive Bayes)
        and saves to combined VotingClassifier model to disk using joblib.
    """

    # Load dataset
    data_path = "data/processed/cleaned_phishing_dataset.csv" 
    try:
        df = pd.read_csv(data_path)
        print(f"Dataset loaded successfully from {data_path}")
    except FileNotFoundError:
        print(f"Error: File not found at path {data_path}")
        return
    
    # Drop rows with missing values in 'cleaned_message' column
    df = df.dropna(subset=['cleaned_message'])

    X = df['cleaned_message']
    y = df['label']

    # Train and split the data  %80 train, %20 test
    # 'Stratify' ensures that the class distribution is preserved in both train and test sets, which is crucial for imbalanced datasets like phishing detection.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Vectorize text data using TF-IDF (Özetle terim ne kadar az dökumanda tekrar ediyor ise IDF değeri o kadar büyük çıkar.)
    print("Converting text to mathematical vectors (TF-IDF)...")
    vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1,2), lowercase=True)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("Initializing XGBoost and Naive Bayes models...")
    # Initialize models
    xgb_model = XGBClassifier(eval_metric='logloss', random_state=43) # Tree based
    nb_model = MultinomialNB() # Probabilistic based

    # Create a Voting Classifier ensemble soft voting (probability based)
    jury2_ensemble = VotingClassifier(
        estimators=[('xgb', xgb_model), ('naive_bayes', nb_model)],
        voting='soft' 
    )

    print("Training the ensemble model...")
    # Train the ensemble model
    jury2_ensemble.fit(X_train_vec, y_train)

    print("Evaluating the model on test data...")
    # Predict and evaluate
    predictions = jury2_ensemble.predict(X_test_vec)
    accuracy = accuracy_score(y_test, predictions)

    #Save model to disk
    print("\nSaving Jury 2 and Vectorizer to 'models/' folder...")
    os.makedirs("models", exist_ok=True)
    joblib.dump(jury2_ensemble, "models/jury2_ensemble.pkl")
    joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")
    print("Success! Models are saved and ready for production.")









    
