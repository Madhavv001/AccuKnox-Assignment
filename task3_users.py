import csv
import sqlite3
import re

def is_valid_email(email):
    # Basic regex for email validation
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def import_csv_to_db(csv_file):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS users 
                      (name TEXT, email TEXT UNIQUE)''')
    
    success_count = 0
    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row['name'].strip()
            email = row['email'].strip().lower()
            
            if is_valid_email(email):
                try:
                    # UNIQUE constraint on email will throw IntegrityError for duplicates
                    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", 
                                   (name, email))
                    success_count += 1
                except sqlite3.IntegrityError:
                    print(f"Skipped duplicate: {email}")
            else:
                print(f"Skipped invalid email: {email}")
                
    conn.commit()
    print(f"\nImport complete. {success_count} valid users added to DB.")
    conn.close()

if __name__ == "__main__":
    import_csv_to_db('users.csv')