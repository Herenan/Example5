from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

URL = "https://webscraper.io/test-sites/e-commerce/scroll/computers/laptops"

def scrape_infinite_scroll():
    """
    สแครปหน้า infinite scroll ของ Web Scraper Test Site (หมวด Laptops)
    ดึง: ชื่อ, ราคา, คำอธิบาย, ลิงก์สินค้า, รีวิว, จำนวนดาว
    """

    # 1) เปิดเบราว์เซอร์ (ใช้ Selenium Manager ของ Selenium 4: ไม่ต้องลง chromedriver เอง)
    # ถ้าอยาก headless:
    # from selenium.webdriver.chrome.options import Options
    # opts = Options(); opts.add_argument("--headless=new")
    # driver = webdriver.Chrome(options=opts)
    driver = webdriver.Chrome()
    driver.get(URL)
    print("--- Starting Scraper ---")

    try:
        # 2) รอ “สินค้าแบทช์แรก” โผล่ (บนเว็บนี้ใช้การ์ด class=thumbnail)
        wait = WebDriverWait(driver, 20)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.thumbnail")))
        print("Initial products loaded.")
    except TimeoutException as e:
        print(f"Error waiting for initial page load: {e}")
        driver.quit()
        return

    # 3) เลื่อนหน้าจอเพื่อโหลดสินค้าทั้งหมด (infinite scroll)
    print("Scrolling to load all products...")
    SCROLL_PAUSE = 1.5             # หน่วงเวลาหลังเลื่อนแต่ละครั้ง
    MAX_NOCHANGE_ROUNDS = 3         # ถ้าเลื่อนแล้วจำนวนสินค้าไม่เพิ่มติดต่อกัน n รอบ → หยุด
    nochange_rounds = 0
    last_count = 0

    while True:
        # เลื่อนลงสุดหน้า
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(SCROLL_PAUSE)

        # เช็คว่ามีการ์ดเพิ่มขึ้นไหม
        cards = driver.find_elements(By.CSS_SELECTOR, "div.thumbnail")
        cur_count = len(cards)

        if cur_count > last_count:
            last_count = cur_count
            nochange_rounds = 0
            # ลองรอสั้น ๆ ให้ชุดนี้โหลดเนื้อหาครบก่อนเลื่อนต่อ
            time.sleep(0.5)
        else:
            nochange_rounds += 1
            if nochange_rounds >= MAX_NOCHANGE_ROUNDS:
                print("Reached the bottom (no more products are loading).")
                break

    # 4) สกัดข้อมูลจากการ์ดทุกใบ
    print("Extracting data...")
    product_cards = driver.find_elements(By.CSS_SELECTOR, "div.thumbnail")
    all_products_data = []

    for idx, card in enumerate(product_cards, start=1):
        try:
            # ส่วนหัวของการ์ดมักอยู่ภายใน .caption
            # ชื่อสินค้า: a.title (บางหน้าอาจอยู่ใน h4 > a, เลยใส่ fallback)
            try:
                a_title = card.find_element(By.CSS_SELECTOR, "a.title")
            except NoSuchElementException:
                a_title = card.find_element(By.CSS_SELECTOR, "h4 > a")

            name = a_title.get_attribute("title") or a_title.text.strip()
            product_link = a_title.get_attribute("href")

            # ราคา: ปกติเป็น h4.pull-right หรือ h4.pull-right.price
            try:
                price_text = card.find_element(By.CSS_SELECTOR, "h4.pull-right.price").text.strip()
            except NoSuchElementException:
                price_text = card.find_element(By.CSS_SELECTOR, "h4.pull-right").text.strip()

            # คำอธิบาย: p.description (ถ้าไม่มีให้เป็นสตริงว่าง)
            try:
                description = card.find_element(By.CSS_SELECTOR, "p.description").text.strip()
            except NoSuchElementException:
                description = ""

            # รีวิว: .ratings > p.pull-right  (เช่น '15 reviews')
            try:
                reviews_text = card.find_element(By.CSS_SELECTOR, ".ratings > p.pull-right").text.strip()
            except NoSuchElementException:
                reviews_text = ""

            # จำนวนดาว: นับ span.glyphicon-star ภายใน .ratings
            stars = len(card.find_elements(By.CSS_SELECTOR, ".ratings .glyphicon-star"))

            all_products_data.append({
                "name": name,
                "price": price_text,
                "description": description,
                "link": product_link,
                "reviews": reviews_text,
                "stars": stars,
            })
        except Exception as e:
            # ถ้าการ์ดไหนโครงสร้างแปลก ก็ข้ามใบที่พังไป
            print(f"[Card #{idx}] Could not extract fully: {e}")

    driver.quit()

    # 5) แสดงผลสรุป
    print("\n--- Scraping Finished ---")
    print(f"Total products found: {len(all_products_data)}")

    print("\nFirst 5 products:")
    for i, p in enumerate(all_products_data[:5], start=1):
        print(f"{i}. {p['name']} | {p['price']} | stars={p['stars']} | {p['link']}")

    return all_products_data


# --- เริ่มการทำงาน ---
if __name__ == "__main__":
    scrape_infinite_scroll()
