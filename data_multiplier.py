import pandas as pd
import random

# --- 1. PHISHING TEMPLATES (LINK & PHONE) ---
PHISH_TEMPLATES_LINK = [
    "Sayın müşterimiz, hesabınız askıya alındı. Hemen doğrulayın: {link}",
    "Kartınızdan şüpheli işlem tespit edildi. İptal için: {link}",
    "Kargonuz teslim edilemedi. Adres güncelleyin: {link}",
    "E-devlet hesabınız kilitlendi. Açmak için: {link}",
    "Bankanızdan güvenlik uyarısı. İşlemi onaylayın: {link}",
    "PTT gönderiniz beklemede. Teslim için formu doldurun: {link}",
    "Hesabınıza giriş denemesi yapıldı. Siz değilseniz: {link}",
    "Faturanıza iade tanımlandı. IBAN giriniz: {link}",
    "Son uyarı! Vergi borcunuz görünüyor. Ödeyin: {link}",
    "Savcılık bildirimi: Hakkınızda dosya açıldı. Görüntülemek için: {link}",
    "Kargo teslim edilemedi, yeniden planlamak için: {link}",
    "Gizli operasyon kapsamında telefonunuz inceleniyor. Doğrulayın: {link}"
]

PHISH_TEMPLATES_PHONE = [
    "Kartınızdan şüpheli işlem tespit edildi. İptal için acil arayın: {phone}",
    "Uzlaşma dosyanız hukuk büromuza devredilmiştir. İletişim: {phone}",
    "Kargonuz teslim edilemedi. Adres teyidi için çağrı merkezimiz: {phone}",
    "Hesabınıza bloke konulmuştur. Kaldırmak için müşteri temsilcisi: {phone}",
    "Tebrikler! 10.000 TL ödül kazandınız. Onaylamak için hemen arayın: {phone}",
    "Siber suçlar birimi: Kimlik doğrulaması için acil dönüş yapınız: {phone}",
    "Hakkınızda icra takibi başlatılmıştır. Mağdur olmamak için arayınız: {phone}",
    "Emniyet Genel Müdürlüğü: İfadeniz alınacaktır. İrtibat no: {phone}"
    "Trafik cezası bildirimi: Detaylar için arayın: {phone}",
]

# --- 2. NORMAL TEMPLATES ---
NORMAL_TEMPLATES = [
    "Bugün toplantı saat 14:00'te, unutma.",
    "Akşam müsait misin kahve içelim mi?",
    "Kargon yarın teslim edilecek bilgin olsun.",
    "Faturan ödendi, iyi günlerde kullan.",
    "Doğum günün kutlu olsun nice senelere!",
    "Yarın okula biraz geç geleceğim.",
    "Siparişin hazırlanıyor teşekkür ederiz.",
    "Hafta sonu plan yapalım mı?",
    "Kargonuz dağıtıma çıkmıştır, gün içinde teslim edilecektir.",
    "Gönderiniz şubeye ulaşmıştır, yarın teslim planlı.",
    "Kartınızla yapılan harcama bilgisi: 250 TL.",
    "Hesabınıza 3.200 TL para girişi olmuştur.",
    "Eve gelirken ekmek alır mısın?",
    "Maç saatini hatırlatır mısın bana?"
]

# --- 3. DYNAMIC ASSETS (LINKS & PHONES) ---
MALICIOUS_LINKS = [
    "http://hukuk-dosya-sorgu.xyz",
    "bit.ly/3423",
    "http://ptt-kargo-onay.com.tr.xyz",
    "http://banka-guvenlik.net",
    "t.co/iptal-onay",
    "http://192.168.1.55/login",
    "cutt.ly/hediye-kazan"
    "http://kgm.moticelu.help.tr",
]

FAKE_PHONES = [
    "0850 484 12 34",
    "0212 900 11 22",
    "0850 222 00 00",
    "+90 555 444 33 22",
    "444 9 999",
    "0312 999 88 77"
]

# --- 4. DATA GENERATION PROCESS ---
generated_data = []
TARGET_COUNT_PER_CLASS = 1000

# Generate Phishing Messages (Label: 1)
for _ in range(TARGET_COUNT_PER_CLASS):
    if random.choice([True, False]):
        template = random.choice(PHISH_TEMPLATES_LINK)
        link = random.choice(MALICIOUS_LINKS)
        message = template.format(link=link)
    else:
        template = random.choice(PHISH_TEMPLATES_PHONE)
        phone = random.choice(FAKE_PHONES)
        message = template.format(phone=phone)
        
    generated_data.append({"message": message, "label": 1})

# Generate Normal Messages (Label: 0)
for _ in range(TARGET_COUNT_PER_CLASS):
    message = random.choice(NORMAL_TEMPLATES)
    
    # 70% chance to add a realistic Turkish SMS suffix
    if random.random() > 0.3:
        suffix_type = random.choice(["b_code", "m_code", "mersis"])
        
        if suffix_type == "b_code":
            # Generates a random B-code like B83374
            b_code = random.randint(100000, 999999)
            message += f" B{b_code}"
            
        elif suffix_type == "m_code":
            # Generates a format like ! m:4848473
            m_code = random.randint(1000000, 9999999)
            message += f"m:{m_code}"
            
        elif suffix_type == "mersis":
            # Generates a format like Mersis:57476447
            mersis_num = random.randint(10000000, 9999999999999999)
            message += f" MERSIS:{mersis_num}"
            
    generated_data.append({"message": message, "label": 0})

# Shuffle the dataset
random.shuffle(generated_data)

# --- 5. EXPORT TO CSV ---
df = pd.DataFrame(generated_data)
filename = "advanced_phishing_dataset_v2.csv"
df.to_csv(filename, index=False, encoding="utf-8-sig")

print(f"Success! {len(df)} rows of data generated.")
print(f"File saved as: {filename}")
print("\n--- Sample Normal Messages ---")
# Show a few examples from normal messages (Label 0) to verify the new suffixes
normal_samples = df[df['label'] == 0].head(5)
for msg in normal_samples['message']:
    print("-", msg)