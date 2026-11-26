Python Books Fetcher

A small Python project that fetches book data from the Open Library Search API, stores it in a local SQLite database, skips duplicates, and prints the saved records.

Features
Fetches books from the Open Library API (q=python, limit=10)
Handles network and API errors gracefully (timeout + raise_for_status)
Creates the SQLite database and table automatically
Uses parameterized queries (? placeholders) to prevent SQL injection
Skips duplicate books (same title, author and year)
Displays all stored records in the terminal
Tech Stack
Tool	Purpose
Python 3	Main language
requests	HTTP calls to the API
sqlite3	Built-in database module
Open Library API	Source of book data
Architecture
High-level overview
JSON response
list of book dicts
INSERT unique rows
SELECT all rows
CREATE TABLE IF NOTEXISTS
controls the flow
Open Library API
fetch_book()
store_books()
books.db - SQLite
display_books()
Terminal output
create_database()
main()
Program flow
No
Yes
No
Yes
Yes
No
done
Start: main()
create_database()
fetch_book()
Books returned?
Print: no books available
For each book: read title,authors, year
Title present?
Already in database?
Skip and count duplicate
INSERT into books
Commit and print summary
display_books()
End
Sequence of interactions
SQLite books.db
Open Library API
main.py
User
SQLite books.db
Open Library API
main.py
User
alt
[not found]
[found]
loop
[each book]
python main.py
CREATE TABLE IF NOT EXISTS books
GET /search.json?q=python&limit=10
JSON with docs list
SELECT id WHERE title, author, year match
INSERT title, author, year
skip duplicate
COMMIT
SELECT all books
rows
print records
Database schema
BOOKS
INTEGER
id
PK
AUTOINCREMENT
TEXT
title
NOT NULL
TEXT
author
comma-separated names
INTEGER
publication_year
first_publish_year
Project Structure
.
├── main.py       # Fetch, store and display logic
├── books.db      # SQLite database (created on first run)
└── README.md
Functions
Function	Description
fetch_book()	Calls the API and returns a list of books, or [] on failure
create_database()	Creates books.db and the books table if missing
store_books(books)	Extracts title, author and year; inserts non-duplicate rows
display_books()	Selects all rows and prints them
main()	Runs the whole pipeline
Getting Started
1. Clone the repository
bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
2. Install dependencies
bash
pip install requests
3. Run
bash
python main.py
Sample Output
database and table created successfully.
successfully fetched 10 books.
10 new books inserted successfully.
0 duplicate books skipped.

========== book record ==========

ID: 1
title: Python Crash Course
Author: Eric Matthes
publication year: 2015
-------------------------------

Running the script again will skip the books that already exist.

Possible Improvements
Let the user choose the search term and limit (command-line arguments)
Add a UNIQUE constraint on (title, author, publication_year)
Use with sqlite3.connect(...) so connections always close
Add logging and unit tests
License

This project is for learning purposes. Feel free to use and modify it.
