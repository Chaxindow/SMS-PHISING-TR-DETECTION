import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"
st.set_page_config(page_title="SMS Oltalama Dedektörü", page_icon="🛡️", layout="centered")
st.title("🛡️ Güvenli Mesaj: Yapay Zeka SMS Dedektörü")
st.markdown("""
Bu sistem, şüpheli SMS'leri **Kural Tabanlı (Regex)**, **XGBoost** ve **BERT (Derin Öğrenme)** modellerinden oluşan bir yapay zeka konseyine göndererek analiz eder.
""")
st.markdown("---")

# GET USER INPUT
user_message = st.text_area("Şüphelendiğiniz SMS'i buraya yapıştırın:", height=100, 
                            placeholder="Örn: Dosyanız icra takibine alınmıştır. Link: bit.ly/dosya")

# ANALYZE BUTTON
if st.button("🔍 Mesajı Analiz Et", use_container_width=True):
    if len(user_message.strip()) < 5:
        st.warning("Lütfen analiz etmek için geçerli bir mesaj girin.")
    else:
        with st.spinner("Mesajınız API üzerinden jürilere gönderiliyor..."):
            try:
                # FastAPI'ye HTTP POST isteği atıyoruz
                response = requests.post(API_URL, json={"message": user_message})
                if response.status_code == 200:
                    sonuc = response.json()
                    st.markdown("### ⚖️ Final Kararı")

                    # Sonucu renkli ekrana basma
                    if "EVET" in sonuc["Dolandırıcı_Mı"]:
                        st.error(f"🚨 **DİKKAT! OLTALAMA (Phishing) İHTİMALİ YÜKSEK!** \n\n**Skor:** {sonuc['FİNAL_SKOR']}")
                    else:
                        st.success(f"✅ **GÜVENLİ!** Bu mesajda dolandırıcılık unsuru bulunamadı. \n\n**Skor:** {sonuc['FİNAL_SKOR']}")
                    
                    st.markdown("---")
                    st.markdown("#### 🧠 Jürilerin Bireysel Oyları")
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Jüri 1 (Regex)", sonuc["Jüri_1_(Regex)"])
                    col2.metric("Jüri 2 (XGBoost)", sonuc["Jüri_2_(ML)"])
                    col3.metric("Jüri 3 (BERT)", sonuc["Jüri_3_(BERT)"])
                else:
                    st.error("API'den geçersiz bir yanıt döndü. Lütfen tekrar deneyin.")
            except requests.exceptions.ConnectionError:
                st.error("Bağlantı Hatası! Arka planda FastAPI sunucusunun (main.py) çalıştığından emin olun.")