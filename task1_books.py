import requests
import sqlite3

# Assumption: Using OpenLibrary public API. 
# In a real scenario, I would add retry logic and API key authentication.
API_URL = "https://openlibrary.org/search.json"
PARAMS = {"q": "python programming", "fields": "title,author_name,first_publish_year", "limit": 5}

def fetch_and_store():
    try:
        response = requests.get(API_URL, params=PARAMS, timeout=10)
        response.raise_for_status()
        data = response.json().get('docs', [])
    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return

    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    
    # Creating table. Using INTEGER PRIMARY KEY for auto-increment.
    cursor.execute('''CREATE TABLE IF NOT EXISTS books 
                      (id INTEGER PRIMARY KEY, title TEXT, author TEXT, year INTEGER)''')
    
    for book in data:
        title = book.get('title', 'Unknown')
        # author_name is a list in this API, taking the first one
        author = book.get('author_name', ['Unknown'])[0] 
        year = book.get('first_publish_year', 0)
        
        # Security note: Always use parameterized queries (?) to prevent SQL injection.
        cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", 
                       (title, author, year))
        
    conn.commit()
    
    print("\n--- Data Retrieved from DB ---")
    for row in cursor.execute("SELECT * FROM books"):
        print(f"Title: {row[1]} | Author: {row[2]} | Year: {row[3]}")
        
    conn.close()

if __name__ == "__main__":
    fetch_and_store()