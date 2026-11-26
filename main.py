import sqlite3
import requests

API_URL= "https://openlibrary.org/search.json?q=python&limit=10"


def fetch_book():
    """here return a list of book in dict,[]on failure"""
    try:
        response=requests.get(API_URL,timeout=15)

        response.raise_for_status() #cheak the API request was success

        data=response.json()#convert json in to dictionary

        book=data.get("docs",[])

        print(f"successfully fatched{len(book)}book.")
        return book
    
    except requests.exceptions.RequestException as error:
        print("API request failed:",error)
        return []

        

#create sqlite database and table
def create_database():
    connection = sqlite3.connect("books.db")
    cursor=connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,publication_year INTEGER
    )
     """)
    connection.commit()
    connection.close()
    print("database and table created successfully.")


def store_books(books):
    """extract title,auther ,year from every book and insert it.use?
    placeholder.Return how many rows were inserted"""
    connection=sqlite3.connect("books.db")
    cursor=connection.cursor()
    inserted_count=0
    skipped_count=0
    for book in books:
        title=book.get("title")
        authors=book.get("author_name",[])
        author=", ".join(authors)

        publication_year=book.get("first_publish_year")

        if not title:
            continue

        cursor.execute("""
             SELECT id FROM books 
             WHERE title=?
             AND author=?
             AND publication_year IS?
        """,(title,author,publication_year))
        existing_book=cursor.fetchone()

        if existing_book:
            skipped_count+= 1
            continue

        cursor.execute(""" 
             INSERT INTO books (title,author,publication_year)
             VALUES(?,?,?)
             """,(title,author,publication_year))
        
        inserted_count += 1

    connection.commit()
    print(f"{inserted_count}new book inserted successfully.")
    print(f"{skipped_count}duplicate books skipped.")
    connection.close()


#retrie and display
def display_books():
    "select all rows and pairs "
    connection=sqlite3.connect("books.db")
    cursor=connection.cursor()
    cursor.execute("""
          SELECT id ,title,author,publication_year
          FROM  books
    """)
    records=cursor.fetchall()
    print("\n========== book record==========\n")

    for record in records:
        print("ID:",record[0])
        print("title",record[1])
        print("Author",record[2])
        print("publication year",record[3])
        print("-------------------------------")
    connection.close()


def main():
    create_database()
    books=fetch_book()
    if books:
        store_books(books)
        display_books()
    else:
        print("no books avilable in store")

if __name__=="__main__":
    main()