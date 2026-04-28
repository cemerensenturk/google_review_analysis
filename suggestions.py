import re
from deep_translator import GoogleTranslator

def generate_suggestions(reviews, lang_code=None):
    positive_keywords = {
        "hızlı|fast|quick": "Hızlı servisiniz müşteriler tarafından takdir ediliyor. Bu standartınızı korumaya özen gösterin.",
        "lezzetli|delicious|tasty": "Yemeklerinizin lezzeti çok beğeniliyor. Popüler menü kalemlerinizi sosyal medyada öne çıkarabilirsiniz.",
        "manzara|view|beautiful": "Mekanınızın atmosferi ve manzarası büyük bir artı. Pazarlama kampanyalarınızda mekanın fotoğraflarını kullanın.",
        "temiz|clean|neat": "Hijyen ve temizlik standartlarınız takdir ediliyor, bu müşterileriniz için çok önemli bir güven unsurudur.",
        "güler yüzlü|friendly|kibar|polite": "Personelinizin yaklaşımı müşteri sadakatini artırıyor. Ekibinizi bu konuda motive edin.",
        "konum|location|merkezi": "Konumunuz büyük bir avantaj sağlıyor. Müşterilerin size kolay ulaşabildiğini vurgulayın.",
        "fiyat|price|uygun|cheap": "Fiyat/performans oranınız ziyaretçileri memnun ediyor. Bu rekabet avantajınızı koruyun."
    }

    negative_keywords = {
        "yavaş|slow|gecikme|late": "Servis hızı konusunda şikayetler var. Yoğun saatlerde mutfak ve servis arasındaki koordinasyonu gözden geçirin.",
        "bekle|wait|sıra": "Müşteriler uzun bekleme sürelerinden şikayetçi. Rezervasyon sistemi veya bekleme alanını iyileştirebilirsiniz.",
        "kaba|rude|ilgisiz|saygısız": "Personel tavrıyla ilgili olumsuz yorumlar mevcut. Ekibinize müşteri ilişkileri ve iletişim eğitimi verin.",
        "pahalı|expensive|fahiş": "Fiyatlarınız bazı müşterilere yüksek gelmiş. Porsiyon büyüklüklerini veya genel fiyatlandırma stratejinizi inceleyin.",
        "pis|dirty|kirli|hijyen": "Temizlik konusunda eleştiriler var. Masaların temizliği ve lavabo hijyeni için acil önlem planı oluşturun.",
        "soğuk|cold|buz": "Yemeklerin sıcaklığı veya mekanın ısısıyla ilgili sorunlar yaşanıyor. Isıtma donanımlarınızı kontrol edin.",
        "gürültü|noisy|sesli": "Mekandaki gürültü seviyesi rahatsızlık yaratıyor. Akustik düzenlemeler veya müzik ses seviyesini optimize etmeyi düşünün."
    }

    pos_suggestions = set()
    neg_suggestions = set()

    for r in reviews:
        text = r.lower()
        
        for pattern, suggestion in positive_keywords.items():
            if re.search(r'\b(' + pattern + r')\b', text):
                pos_suggestions.add(suggestion)
                
        for pattern, suggestion in negative_keywords.items():
            if re.search(r'\b(' + pattern + r')\b', text):
                neg_suggestions.add(suggestion)

    pos_list = list(pos_suggestions)
    neg_list = list(neg_suggestions)

    if lang_code and lang_code != "tr":
        try:
            translator = GoogleTranslator(source='tr', target=lang_code)
            pos_list = [translator.translate(s) for s in pos_list]
            neg_list = [translator.translate(s) for s in neg_list]
        except:
            pass

    return {
        "positive": pos_list,
        "negative": neg_list
    }