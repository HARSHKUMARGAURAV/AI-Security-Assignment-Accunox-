# Python Books Fetcher

A small Python project that fetches book data from the [Open Library Search API](https://openlibrary.org/dev/docs/api/search), stores it in a local **SQLite** database, skips duplicates, and prints the saved records.

## Features

- Fetches books from the Open Library API (`q=python`, `limit=10`)
- Handles network and API errors gracefully (timeout + `raise_for_status`)
- Creates the SQLite database and table automatically
- Uses parameterized queries (`?` placeholders) to prevent SQL injection
- Skips duplicate books (same title, author and year)
- Displays all stored records in the terminal

## Tech Stack

| Tool | Purpose |
| --- | --- |
| Python 3 | Main language |
| `requests` | HTTP calls to the API |
| `sqlite3` | Built-in database module |
| Open Library API | Source of book data |

## Architecture

### High-level overview

```mermaid
flowchart LR
    A["Open Library API"] -->|"JSON response"| B["fetch_book()"]
    B -->|"list of book dicts"| C["store_books()"]
    C -->|"INSERT unique rows"| D[("books.db - SQLite")]
    D -->|"SELECT all rows"| E["display_books()"]
    E --> F["Terminal output"]

    G["create_database()"] -->|"CREATE TABLE IF NOT EXISTS"| D
    H["main()"] -.->|"controls the flow"| G
    H -.-> B
    H -.-> C
    H -.-> E
```

### Program flow

```mermaid
flowchart TD
    Start(["Start: main()"]) --> Create["create_database()"]
    Create --> Fetch["fetch_book()"]
    Fetch --> Ok{"Books returned?"}
    Ok -- "No" --> Msg["Print: no books available"]
    Ok -- "Yes" --> Loop["For each book: read title, authors, year"]
    Loop --> HasTitle{"Title present?"}
    HasTitle -- "No" --> Loop
    HasTitle -- "Yes" --> Dup{"Already in database?"}
    Dup -- "Yes" --> Skip["Skip and count duplicate"]
    Dup -- "No" --> Insert["INSERT into books"]
    Skip --> Loop
    Insert --> Loop
    Loop -- "done" --> Commit["Commit and print summary"]
    Commit --> Show["display_books()"]
    Show --> End(["End"])
    Msg --> End
```

### Sequence of interactions

```mermaid
sequenceDiagram
    participant U as User
    participant M as main.py
    participant API as Open Library API
    participant DB as SQLite books.db

    U->>M: python main.py
    M->>DB: CREATE TABLE IF NOT EXISTS books
    M->>API: GET /search.json?q=python&limit=10
    API-->>M: JSON with docs list
    loop each book
        M->>DB: SELECT id WHERE title, author, year match
        alt not found
            M->>DB: INSERT title, author, year
        else found
            M-->>M: skip duplicate
        end
    end
    M->>DB: COMMIT
    M->>DB: SELECT all books
    DB-->>M: rows
    M-->>U: print records
```

### Database schema

```mermaid
erDiagram
    BOOKS {
        INTEGER id PK "AUTOINCREMENT"
        TEXT title "NOT NULL"
        TEXT author "comma-separated names"
        INTEGER publication_year "first_publish_year"
    }
```

## Project Structure

```
.
├── main.py       # Fetch, store and display logic
├── books.db      # SQLite database (created on first run)
└── README.md
```

## Functions

| Function | Description |
| --- | --- |
| `fetch_book()` | Calls the API and returns a list of books, or `[]` on failure |
| `create_database()` | Creates `books.db` and the `books` table if missing |
| `store_books(books)` | Extracts title, author and year; inserts non-duplicate rows |
| `display_books()` | Selects all rows and prints them |
| `main()` | Runs the whole pipeline |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
```

### 2. Install dependencies

```bash
pip install requests
```

### 3. Run

```bash
python main.py
```

## Sample Output

```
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
```

Running the script again will skip the books that already exist.

## Possible Improvements

- Let the user choose the search term and limit (command-line arguments)
- Add a `UNIQUE` constraint on `(title, author, publication_year)`
- Use `with sqlite3.connect(...)` so connections always close
- Add logging and unit tests

## License

This project is for learning purposes. Feel free to use and modify it.
