import pandas as pd
import re #regex
import os 

# Creating file path
raw_data_path = "../data/raw/advanced_phishing_dataset_v2.csv"
procced_data_path = "../data/processed/cleaned_phishing_dataset.csv"

# Reading the raw data
print("Loading raw data from: ", raw_data_path)
df = pd.read_csv(raw_data_path)

# Cleaning the data
def clean_text(text) -> str:
    text = text.replace("I","ı").replace("İ", "i").lower()
    text = re.sub(r'http\S+|www.\S+|bit.ly\S+|\S+\.xyz|t\.co\S+|cutt\.ly\S+', ' url_mask ', text)
    text = re.sub(r'\d+', ' number_mask ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# Applying the cleaning data 
print("Data has been cleaning and masking.")
df['cleaned_message'] = df['message'].apply(clean_text)

# Saving the cleaned data
os.makedirs("../data/processed", exist_ok=True)
df.to_csv(procced_data_path, index=False, encoding='utf-8-sig')
print("Cleaned data has been saved to: ", procced_data_path)
