# Google Maps Review Analyzer

[🇹🇷 Türkçe Sürüm Aşağıdadır](#türkçe)

## English

### Description
Google Maps Review Analyzer is a powerful web application built with Streamlit that allows you to scrape, analyze, and visualize reviews from any Google Maps location. It uses Playwright for efficient web scraping, VADER for sentiment analysis, and provides deep insights including word clouds and actionable suggestions based on customer feedback.

### Features
- **Fast & Reliable Scraping**: Uses Playwright to extract up to 500 reviews directly from Google Maps links.
- **Multilingual Support**: Supports scraping reviews in their original language or forcing translation to Turkish, English, or Italian. Sentiments are analyzed seamlessly using real-time translation pipelines (`deep-translator`).
- **Sentiment Analysis**: Uses `vaderSentiment` to calculate positive, negative, neutral, and compound scores for each review.
- **Visualizations**: Automatically generates WordClouds to highlight frequently used keywords in the reviews.
- **Actionable Insights**: Smart suggestions engine that categorizes feedback into positive opportunities and areas for improvement.
- **CSV Export**: Download the fully analyzed review data in CSV format for further offline analysis.

### Tech Stack
- **Frontend**: Streamlit
- **Web Scraping**: Playwright
- **NLP & Sentiment Analysis**: VADER Sentiment, Deep Translator
- **Visualizations**: WordCloud, Matplotlib
- **Data Manipulation**: Pandas

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory.

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright Browsers**:
   ```bash
   playwright install
   ```

### Usage

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Open the provided Local URL in your browser.
3. Paste a valid Google Maps link into the text input.
4. Select your preferred language for pulling the reviews.
5. Click **"Analiz Et"** (Analyze) and wait for the results!

---

<a name="türkçe"></a>
## Türkçe

### Açıklama
Google Maps Review Analyzer (Google Haritalar Yorum Analizi), herhangi bir Google Haritalar konumundaki müşteri yorumlarını çekmenize, analiz etmenize ve görselleştirmenize olanak tanıyan, Streamlit ile geliştirilmiş güçlü bir web uygulamasıdır. Web kazıma işlemleri için Playwright, duygu analizi (sentiment analysis) için VADER kullanır ve müşteri geri bildirimlerine dayanarak kelime bulutları (wordcloud) ve eyleme dönüştürülebilir öneriler sunar.

### Özellikler
- **Hızlı ve Güvenilir Kazıma (Scraping)**: Google Haritalar linklerinden 500'e kadar yorumu doğrudan çekmek için Playwright kullanır.
- **Çoklu Dil Desteği**: Yorumları orijinal dilinde çekebileceğiniz gibi Türkçe, İngilizce veya İtalyanca dillerine zorlayarak çekmeyi de destekler. Duygu analizi, `deep-translator` kullanılarak gerçek zamanlı çeviri hatları üzerinden sorunsuzca yapılır.
- **Duygu Analizi (Sentiment Analysis)**: Her bir yorum için pozitif, negatif, nötr ve genel (compound) duygu skorlarını hesaplamak için `vaderSentiment` kullanır.
- **Görselleştirmeler**: Yorumlarda sıkça kullanılan anahtar kelimeleri vurgulamak için otomatik olarak Kelime Bulutları (WordClouds) oluşturur.
- **Aksiyon Alınabilir İçgörüler (Öneriler)**: Geri bildirimleri "Pozitif Geri Bildirimler & Fırsatlar" ve "İyileştirme Alanları" olarak kategorize eden akıllı öneri motoru.
- **CSV Dışa Aktarma**: Çevrimdışı inceleme ve raporlama için analiz edilen yorum verilerini CSV formatında indirme imkanı.

### Teknolojiler (Tech Stack)
- **Arayüz (Frontend)**: Streamlit
- **Web Scraping**: Playwright
- **NLP & Duygu Analizi**: VADER Sentiment, Deep Translator
- **Görselleştirme**: WordCloud, Matplotlib
- **Veri Manipülasyonu**: Pandas

### Kurulum

1. Proje dizinine gidin.

2. **Gerekli kütüphaneleri yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Playwright Tarayıcılarını yükleyin**:
   ```bash
   playwright install
   ```

### Kullanım

1. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run app.py
   ```
2. Tarayıcınızda açılan yerel URL'ye (Local URL) gidin.
3. Geçerli bir Google Haritalar bağlantısını (linkini) metin kutusuna yapıştırın.
4. Yorumları çekmek istediğiniz dili seçin.
5. **"Analiz Et"** butonuna tıklayın ve sonuçların gelmesini bekleyin!
