import requests
from bs4 import BeautifulSoup

def scrape_first_author_profile():
    """
    ฟังก์ชันสำหรับดึงข้อมูลโปรไฟล์ของนักเขียนคนแรกบนหน้าเว็บ
    """
    base_url = "http://quotes.toscrape.com"
    
    # --- ขั้นตอนที่ 1 & 2: เข้าหน้าหลักและหาคำคมแรก ---
    print("1. Accessing main page...")
    try:
        main_page_response = requests.get(base_url)
        main_page_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching main page: {e}")
        return

    main_soup = BeautifulSoup(main_page_response.text, 'lxml')
    
    # ใช้ .find() เพื่อหา div ของคำคมอันแรกที่เจอ
    first_quote_div = main_soup.find('div', class_='quote')
    
    if not first_quote_div:
        print("Could not find the first quote.")
        return

    # --- ขั้นตอนที่ 3: ค้นหาลิงก์โปรไฟล์ ---
    print("2. Finding author profile link...")
    # ค้นหา Tag <a> ที่อยู่ภายใน first_quote_div
    author_link_tag = first_quote_div.find('a', text='(about)')
    
    if not author_link_tag or 'href' not in author_link_tag.attrs:
        print("Could not find the author's 'about' link.")
        return
        
    # สกัด relative URL (เช่น /author/Albert-Einstein)
    author_relative_url = author_link_tag['href']
    
    # --- ขั้นตอนที่ 4: สร้าง URL สมบูรณ์และเข้าถึงหน้าโปรไฟล์ ---
    author_full_url = base_url + author_relative_url
    print(f"3. Accessing author profile: {author_full_url}")
    
    try:
        author_page_response = requests.get(author_full_url)
        author_page_response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching author page: {e}")
        return

    author_soup = BeautifulSoup(author_page_response.text, 'lxml')

    # --- ขั้นตอนที่ 5: สกัดข้อมูลชีวประวัติ ---
    print("4. Extracting author details...")
    try:
        full_name = author_soup.find('h3', class_='author-title').get_text(strip=True)
        birth_date = author_soup.find('span', class_='author-born-date').get_text(strip=True)
        birth_location = author_soup.find('span', class_='author-born-location').get_text(strip=True)
    except AttributeError as e:
        print(f"Could not find all author details. A required tag may be missing. Error: {e}")
        return

    # --- ขั้นตอนที่ 6: แสดงผลลัพธ์ ---
    print("\n--- Author Profile ---")
    print(f"Full Name: {full_name}")
    print(f"Birth Date: {birth_date}")
    print(f"Birth Location: {birth_location}")
    print("----------------------")


# --- เริ่มการทำงาน ---
if __name__ == "__main__":
    scrape_first_author_profile()