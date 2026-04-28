import streamlit as st
import pandas as pd
from scraper import get_reviews
from sentiment import analyze_reviews, summary
from wordcloud_utils import create_wordcloud
from suggestions import generate_suggestions

st.title("Google Review Analyzer 🚀")

url = st.text_input("Google Maps Link")

lang_options = {
    "Orijinal / Tarayıcı Dili": None,
    "Türkçe (TR)": "tr",
    "İngilizce (EN)": "en",
    "İtalyanca (IT)": "it"
}
selected_lang = st.selectbox("Yorumları Hangi Dilde Çekmek İstersiniz?", list(lang_options.keys()))
lang_code = lang_options[selected_lang]

if st.button("Analiz Et"):
    st.info("Review verileri çekiliyor. Lütfen bekleyin...")
    progress_text = st.empty()
    
    def update_progress(count):
        progress_text.text(f"⏳ Bulunan Review Sayısı: {count}")

    with st.spinner("Tarayıcı çalışıyor..."):
        reviews = get_reviews(url, max_reviews=500, progress_callback=update_progress, lang_code=lang_code)
        progress_text.empty()

    if len(reviews) == 0:
        st.error("Yeterli review bulunamadı")
    else:
        st.success(f"{len(reviews)} review bulundu")

        # Sentiment
        scores, translated_reviews = analyze_reviews(reviews, lang_code=lang_code)
        result = summary(scores)

        # CSV Export
        df = pd.DataFrame({
            "Yorum": translated_reviews,
            "Pozitif Skor": [s["pos"] for s in scores],
            "Negatif Skor": [s["neg"] for s in scores],
            "Nötr Skor": [s["neu"] for s in scores],
            "Genel Skor (Compound)": [s["compound"] for s in scores]
        })
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Analiz Verilerini İndir (CSV)",
            data=csv,
            file_name='review_analizi.csv',
            mime='text/csv',
        )

        st.subheader("Duygu Analizi")
        st.write(result)

        # Wordcloud
        st.subheader("WordCloud")
        fig = create_wordcloud(translated_reviews)
        st.pyplot(fig)

        # Suggestions
        st.subheader("Öneriler")
        suggestions = generate_suggestions(reviews, lang_code=lang_code)

        st.markdown("#### 🌟 Pozitif Geri Bildirimler & Fırsatlar")
        if suggestions.get("positive"):
            for s in suggestions["positive"]:
                st.success(s)
        else:
            st.info("Yeterli pozitif veri veya anahtar kelime bulunamadı.")

        st.markdown("#### ⚠️ İyileştirme Alanları (Negatif)")
        if suggestions.get("negative"):
            for s in suggestions["negative"]:
                st.error(s)
        else:
            st.info("Önemli bir negatif şikayet veya anahtar kelime bulunamadı.")