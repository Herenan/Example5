import requests
from bs4 import BeautifulSoup

def resilient_scraper(urls):
    """
    Scraper ที่ทนทาน สามารถจัดการกับ Error ประเภทต่างๆ ได้
    """
    print("--- Starting Resilient Scraper ---")
    
    for url in urls:
        print(f"\n>>> Processing URL: {url}")
        
        try:
            # 1. จัดการ Connection Error และ Timeout
            response = requests.get(url, timeout=10)
            
            # 2. จัดการ HTTP Error (4xx, 5xx)
            response.raise_for_status()

            # --- ถ้าโค้ดทำงานมาถึงตรงนี้ได้ แสดงว่า Request สำเร็จ (Status 200) ---
            soup = BeautifulSoup(response.text, 'lxml')
            
            # 3. จัดการ Element Not Found Error (หาคำคมแรก)
            first_quote_tag = soup.find('span', class_='text')
            if first_quote_tag:
                quote_text = first_quote_tag.get_text(strip=True)
                print(f"✅ Success! First Quote: \"{quote_text}\"")
            else:
                print("⚠️ Found no quotes on this page.")
                
            # 3.1. จำลองการหา Element ที่ไม่มีอยู่จริง
            non_existent_tag = soup.find('div', class_='non-existent-class')
            if non_existent_tag is None:
                print("✅ Gracefully handled: 'non-existent-class' was not found, as expected.")
            else:
                # กรณีนี้ไม่ควรจะเกิดขึ้น
                print("Found something unexpected.")

        except requests.exceptions.HTTPError as e:
            # เกิดขึ้นเมื่อ response.raise_for_status() ทำงานกับ status code 4xx/5xx
            print(f"❌ HTTP Error occurred: {e}")
            
        except requests.exceptions.RequestException as e:
            # ดักจับ Error ที่กว้างกว่า เช่น ConnectionError, Timeout, DNS Error
            print(f"❌ Connection Error or other network issue: {e}")
            
        except Exception as e:
            # ดักจับ Error อื่นๆ ที่ไม่คาดคิด เพื่อไม่ให้โปรแกรมล่ม
            print(f"❌ An unexpected error occurred: {e}")
            
    print("\n--- Scraper finished processing all URLs. ---")


# --- เริ่มการทำงาน ---
if __name__ == "__main__":
    urls_to_scrape = [
        'https://quotes.toscrape.com/page/1/',
        'https://quotes.toscrape.com/page/999/',
        'http://a-domain-that-does-not-exist.com',
        'https://quotes.toscrape.com/page/2/',
        'https://httpbin.org/status/500'
    ]
    resilient_scraper(urls_to_scrape)