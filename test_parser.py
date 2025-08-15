from bs4 import BeautifulSoup

def test_local_html_file():
    print("--- Starting Final Test from local HTML file ---")
    try:
        with open('debug_page.html', 'r', encoding='utf-8') as f:
            html_content = f.read()
            
        soup = BeautifulSoup(html_content, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        print(f"Result: Found {len(books)} books.")
        if books:
            print("Test PASSED! BeautifulSoup can find the elements correctly.")
        else:
            print("Test FAILED! Someting is still wrong with the parser or selector.")
            
    except FileNotFoundError:
        print("Error: debug_page.html not found. Please run the main script again first.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        
if __name__ == "__main__":
    test_local_html_file()