from playwright.sync_api import sync_playwright
import time
import re

def get_reviews(url, max_reviews=100, progress_callback=None, lang_code=None):
    reviews = []

    with sync_playwright() as p:
        # Create a new context with locale to force language at browser level
        context_args = {}
        if lang_code == "tr":
            context_args["locale"] = "tr-TR"
        elif lang_code == "en":
            context_args["locale"] = "en-US"
        elif lang_code == "it":
            context_args["locale"] = "it-IT"

        browser = p.chromium.launch(headless=False)
        context = browser.new_context(**context_args)
        context.add_cookies([{
            "name": "CONSENT",
            "value": "YES+cb.20230101-00-p0.en+FX+000",
            "domain": ".google.com",
            "path": "/"
        }])
        page = context.new_page()

        # If it's not a shortlink, append hl before navigating
        if "maps.app.goo.gl" not in url and lang_code:
            if '?' in url:
                url += f"&hl={lang_code}"
            else:
                url += f"?hl={lang_code}"

        page.goto(url)
        page.wait_for_timeout(3000)

        # Cookie banner click (just in case)
        for text in ["Accept all", "Tümünü kabul et", "Kabul et", "Accetta tutto", "Rifiuta tutto", "Reject all"]:
            try:
                page.locator(f'button:has-text("{text}")').first.click(timeout=1000)
                page.wait_for_timeout(1000)
            except:
                pass

        # If it WAS a shortlink, now we are on the resolved page. Append hl and reload.
        if "maps.app.goo.gl" in url and lang_code:
            current_url = page.url
            if f"hl={lang_code}" not in current_url and "consent.google" not in current_url:
                if '?' in current_url:
                    current_url += f"&hl={lang_code}"
                else:
                    current_url += f"?hl={lang_code}"
                page.goto(current_url)
                page.wait_for_timeout(3000)

        # 🔥 review panel aç
        try:
            page.locator('button[role="tab"]', has_text=re.compile(r"(reviews|recensioni|yorumlar|yorum|rezensionen|avis)", re.IGNORECASE)).first.click(timeout=5000)
            time.sleep(5)
            print("Panel açıldı")
        except Exception as e:
            print("Panel açılamadı:", e)

        # 🔥 scroll işlemi öncesi kontrol
        try:
            page.wait_for_selector('div[data-review-id]', timeout=10000)
        except:
            print("Review elementleri bulunamadı, alternatif buton deneniyor...")
            try:
                page.locator('button', has_text=re.compile(r"\d+\s+(reviews|yorum|recensioni|avis|rezensionen)", re.IGNORECASE)).first.click(timeout=5000)
                time.sleep(5)
                page.wait_for_selector('div[data-review-id]', timeout=10000)
            except Exception as e:
                print("Alternatif yöntem de başarısız oldu:", e)

        previous_count = 0

        js_scroll = """
        () => {
            const reviewElements = document.querySelectorAll('div[data-review-id]');
            if (reviewElements.length === 0) return;
            const lastReview = reviewElements[reviewElements.length - 1];
            let parent = lastReview.parentElement;
            while (parent) {
                const style = window.getComputedStyle(parent);
                if (style.overflowY === 'scroll' || style.overflowY === 'auto' || style.overflow === 'scroll' || style.overflow === 'auto') {
                    parent.scrollBy(0, 5000);
                    return;
                }
                parent = parent.parentElement;
            }
        }
        """

        for _ in range(50):
            page.evaluate(js_scroll)
            time.sleep(2)

            current_count = len(page.locator('div[data-review-id]').all())
            
            if progress_callback:
                progress_callback(current_count)

            print("Şu anki review:", current_count)

            if current_count == previous_count:
                print("Yeni review gelmiyor, duruyor")
                break

            previous_count = current_count

        review_elements = page.locator('div[data-review-id]').all()

        print("Bulunan review element:", len(review_elements))

        unique_reviews = []
        for r in review_elements:
            text_element_locator = r.locator('.wiI7pd')
            if text_element_locator.count() > 0:
                text = text_element_locator.first.inner_text().strip()
                if text and len(text.split()) > 3 and text not in unique_reviews:
                    unique_reviews.append(text)
            else:
                text_lines = r.inner_text().split('\n')
                if text_lines:
                    longest_line = max(text_lines, key=len).strip()
                    if len(longest_line.split()) > 3 and longest_line not in unique_reviews:
                        if "Local Guide" not in longest_line and "reviews" not in longest_line and "yorum" not in longest_line:
                            unique_reviews.append(longest_line)

            if len(unique_reviews) >= max_reviews:
                break

        browser.close()

    return unique_reviews