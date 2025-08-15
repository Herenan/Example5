import requests
import schedule
import time
import logging
import csv
from datetime import datetime

# --- 2. ตั้งค่าระบบ Logging ---
logging.basicConfig(
    filename='status_checker.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# --- ข้อมูลตั้งต้น ---
URLS_TO_CHECK = [
    'https://httpbin.org/status/200',
    'https://httpbin.org/status/503' 
]
CSV_FILENAME = 'status_history.csv'

# --- 1. สร้างฟังก์ชัน Scrape ---
def check_server_status(url):
    """ส่ง Request ไปยัง URL และคืนค่า status code และ reason"""
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() # โยน HTTPError ถ้า status ไม่ใช่ 2xx
        return {'status_code': response.status_code, 'reason': response.reason}
    except requests.exceptions.HTTPError as e:
        # ดักจับเฉพาะ HTTP Error ที่เกิดจาก raise_for_status()
        return {'status_code': e.response.status_code, 'reason': e.response.reason}
    except requests.exceptions.RequestException as e:
        # ดักจับ Error อื่นๆ เช่น ConnectionError, Timeout
        logging.error(f"A critical network error occurred for {url}: {e}")
        return None

# --- 3. สร้างฟังก์ชันสำหรับบันทึก CSV ---
def append_to_csv(data):
    """บันทึกข้อมูลต่อท้ายไฟล์ CSV"""
    # ใช้ 'a' (append mode) เพื่อเขียนต่อท้ายไฟล์เดิม
    with open(CSV_FILENAME, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        writer.writerow([timestamp, data['status_code'], data['reason']])

# --- ฟังก์ชันหลักที่จะถูกเรียกใช้ตามตารางเวลา ---
def job():
    """
    งานหลักที่รวมทุกขั้นตอน: ตรวจสอบ, บันทึก Log, และบันทึก CSV
    """
    logging.info("--- Starting server status check cycle ---")
    for url in URLS_TO_CHECK:
        result = check_server_status(url)
        
        if result: # ตรวจสอบว่า check_server_status คืนค่ามาหรือไม่
            if result['status_code'] == 200:
                logging.info(f"OK - URL: {url}, Status: {result['status_code']}")
            else:
                logging.warning(f"FAIL - URL: {url}, Status: {result['status_code']} {result['reason']}")
            
            append_to_csv(result)

# --- 4. ตั้งเวลาทำงาน ---
schedule.every(10).seconds.do(job)

print("✅ Scheduler started. Will check server status every 10 seconds.")
print("Press Ctrl+C to stop.")

# เริ่มต้นเขียน Header ของ CSV ถ้าไฟล์ยังไม่มี
try:
    with open(CSV_FILENAME, 'x', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp', 'status_code', 'reason'])
except FileExistsError:
    pass # ถ้าไฟล์มีอยู่แล้วก็ไม่ต้องทำอะไร

# ลูปหลักเพื่อให้ Scheduler ทำงาน
while True:
    schedule.run_pending()
    time.sleep(1)