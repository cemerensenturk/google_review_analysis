from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator
from concurrent.futures import ThreadPoolExecutor

analyzer = SentimentIntensityAnalyzer()

def process_single_review(args):
    r, lang_code = args
    
    # Translate to English for VADER analysis
    try:
        translator_en = GoogleTranslator(source='auto', target='en')
        text_en = translator_en.translate(r[:4999])
    except Exception:
        text_en = r
        
    score = analyzer.polarity_scores(text_en)
    
    # Translate to user's selected language for display
    translated_display = r
    if lang_code and lang_code != "original":
        try:
            translator_display = GoogleTranslator(source='auto', target=lang_code)
            translated_display = translator_display.translate(r[:4999])
        except Exception:
            pass
            
    return score, translated_display

def analyze_reviews(reviews, lang_code=None):
    args = [(r, lang_code) for r in reviews]
    with ThreadPoolExecutor(max_workers=20) as executor:
        results = list(executor.map(process_single_review, args))
        
    scores = [res[0] for res in results]
    translated_reviews = [res[1] for res in results]
    
    return scores, translated_reviews


def summary(scores):
    pos = sum(1 for s in scores if s['compound'] > 0.05)
    neg = sum(1 for s in scores if s['compound'] < -0.05)
    neu = len(scores) - pos - neg

    return {
        "positive": pos,
        "negative": neg,
        "neutral": neu
    }