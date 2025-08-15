import requests
from bs4 import BeautifulSoup
import csv
import re

def get_star_rating(star_tag):
    # แปลง class ของดาว (เช่น 'star-rating Four') ให้เป็นตัวเลข
    # class ของดาวจะอยู่ที่ตำแหน่งที่ 2 ใน list ของ class (ตำแหน่งแรกคือ 'star-rating')
    rating_text = star_tag['class'][1]
    rating_map = {
        'One' : 1,
        'Two' : 2,
        'Three' : 3,
        'Four' : 4,
        'Five' : 5
    }
    return rating_map.get(rating_text, 0)

def scrape_books():
    
    # ฟังห์ชันหลักในการ Scrape ข้อมูลหนังสือ
    base_url = 'http://books.toscrape.com/catalogue/'
    current_url = base_url + 'page-1.html'
    all_books_data = []
    
    page_number = 1
    
    # กำหนด Headers
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    # วนลูปทำงานตราบใดที่ยังมี URL ของหน้าถัดไป
    while current_url:
        print(f"Scraping page {page_number}: {current_url}")
        
        response = requests.get(current_url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to fetch page: {current_url}")
            break
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        with open('debug_page.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())
        print("HTML for debugging has been saved to debug_page.html")
        
        # ค้นหา "การ์ด" ของหนังสือแต่ละเล่ม
        books_on_page = soup.find_all('article', class_='product_pod')
        
        print(f"Found {len(books_on_page)} books on this page.")
        
        for book in books_on_page:
            # ดึงข้อมูลชื่อหนังสือและราคา
            title = book.h3.a['title']
            price_text = book.find('p', class_='price_color').get_text(strip=True)
            price_string_cleaned = re.sub(r'[^\d.]', '', price_text)
            # แปลงราคาเป็นตัวเลข float
            price = float(price_string_cleaned)
            
            # ดึงสถานะสต็อก
            availability = book.find('p', class_='instock availability').get_text(strip=True)
            
            # ดึงและแปลงคะแนนดาว
            star_tag = book.find('p', class_='star-rating')
            rating = get_star_rating(star_tag)
            
            # เพิ่มข้อมูลที่ได้ลงใน List
            all_books_data.append({
                'title' : title,
                'price' : price,
                'availability' : availability,
                'rating' : rating
            })
        # ค้นหาปุ่ม "Next" เพื่อไปยังหน้าถัดไป
        next_button = soup.find('li', class_='next')
        if next_button:
            # สร้าง URL ของหน้าถัดไป
            next_page_href = next_button.a['href']
            current_url = base_url + next_page_href
            page_number += 1
        else:
            # ถ้าไม่เจอปุ่ม Next ให้หยุดการทำงาน
            current_url = None
            
    return all_books_data

def save_to_csv(data, filename='books_data.csv'):

    # บันทึกข้อมูลลงไฟล์ CSV
    if not data:
        print("No data to save.")
        return
    
    # ดึง header จาก key ของ dictionary ตัวแรก
    headers = data[0].keys()
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader() # เขียนหัวคอลัมน์
        writer.writerows(data) # เขียนข้อมูลทั้งหมด
        
    print(f"Data successfully saved to {filename}")
    
# --- เริ่มการทำงาน ---
if __name__ == "__main__":
    scraped_data = scrape_books()
    save_to_csv(scraped_data)