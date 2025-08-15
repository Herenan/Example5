import csv
import json
import sqlite3

# ข้อมูลตั้งต้น
product_data = [
    {'product_id': 'P001', 'name': 'Laptop Pro X', 'category': 'Electronics', 'stock_details': {'quantity': 25, 'warehouse_location': 'A1-01'}},
    {'product_id': 'P002', 'name': 'Coffee Maker', 'category': 'Home Appliances', 'stock_details': {'quantity': 50, 'warehouse_location': 'B2-05'}},
    {'product_id': 'P003', 'name': 'Python Programming Book', 'category': 'Books', 'stock_details': {'quantity': 120, 'warehouse_location': 'C1-10'}}
]

def save_as_csv(data):
    """Task 1: บันทึกเป็นไฟล์ CSV"""
    print("Executing Task 1: Saving to CSV...")
    
    # 1. ทำให้ข้อมูลแบน (Flatten)
    flattened_data = []
    for item in data:
        flattened_item = {
            'product_id': item['product_id'],
            'name': item['name'],
            'category': item['category'],
            'quantity': item['stock_details']['quantity'],
            'warehouse_location': item['stock_details']['warehouse_location']
        }
        flattened_data.append(flattened_item)
        
    # 2. & 3. สร้างไฟล์ CSV พร้อม Header
    filename = 'inventory.csv'
    headers = ['product_id', 'name', 'category', 'quantity', 'warehouse_location']
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(flattened_data)
        
    print(f"Data saved to {filename}\n")

def save_as_json(data):
    """Task 2: บันทึกเป็นไฟล์ JSON"""
    print("Executing Task 2: Saving to JSON...")
    filename = 'inventory.json'
    
    with open(filename, 'w', encoding='utf-8') as f:
        # 3. ใช้ indent=4 เพื่อจัดรูปแบบ
        json.dump(data, f, indent=4, ensure_ascii=False)
        
    print(f"Data saved to {filename}\n")

def save_to_sqlite(data):
    """Task 3: บันทึกเป็น SQLite Database"""
    print("Executing Task 3: Saving to SQLite DB...")
    filename = 'inventory.db'
    conn = sqlite3.connect(filename)
    cursor = conn.cursor()
    
    # 2. สร้างตาราง
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER,
            location TEXT
        )
    ''')
    
    # 3. เพิ่มข้อมูล
    for item in data:
        # ใช้ placeholders (?) เพื่อป้องกัน SQL Injection
        cursor.execute('''
            INSERT OR IGNORE INTO products (product_id, name, category, quantity, location)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            item['product_id'],
            item['name'],
            item['category'],
            item['stock_details']['quantity'],
            item['stock_details']['warehouse_location']
        ))
        
    conn.commit()
    conn.close()
    
    print(f"Data saved to {filename}\n")


# --- เริ่มการทำงาน ---
if __name__ == "__main__":
    save_as_csv(product_data)
    save_as_json(product_data)
    save_to_sqlite(product_data)
    print("All tasks completed.")