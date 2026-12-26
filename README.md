# AccuKnox Assignment 1 - Data Pipelines & Security

This repository contains the solutions for the 3 coding tasks. 

## How to Run
1. Make sure you have Python 3.8+ installed.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the tasks individually:
   - `python task1_books.py`
   - `python task2_scores.py`
   - `python task3_users.py`

## Assumptions Made
- **Task 1:** Used the OpenLibrary public API since no specific API was mentioned in the prompt. 
- **Task 2:** Mocked the API response with a Python list. Setting up a full local server for a simple visualization task felt like overkill, but the function `mock_api_fetch()` simulates the JSON response structure.
- **Task 3:** Created a dummy `users.csv` file with some intentional bad data (invalid emails, duplicates) to test the validation and UNIQUE constraints.

## Security & Code Quality Thoughts
- **SQL Injection:** In all SQLite operations, I strictly used parameterized queries (`?` placeholders) instead of f-strings. This is the most basic but crucial step to prevent SQLi.
- **Input Validation:** In Task 3, I added a regex check for emails before they even hit the database query. Defense in depth.
- **Error Handling:** Added basic try-except blocks for API calls and database constraints so the script doesn't just crash silently.