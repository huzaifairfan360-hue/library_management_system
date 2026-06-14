"""
database.py
Handles all SQLite database operations for the Library Management System.
"""

import sqlite3

DB_NAME = "library.db"


def get_connection():
    """Returns a connection object to the SQLite database."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Creates the required tables if they do not already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # Books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE,
            quantity INTEGER NOT NULL DEFAULT 1,
            available INTEGER NOT NULL DEFAULT 1
        )
    """)

    # Members table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE
        )
    """)

    # Issued books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issued_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books (id),
            FOREIGN KEY (member_id) REFERENCES members (id)
        )
    """)

    conn.commit()
    conn.close()


# ---------------- BOOK OPERATIONS ----------------

def add_book(title, author, isbn, quantity):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO books (title, author, isbn, quantity, available)
        VALUES (?, ?, ?, ?, ?)
    """, (title, author, isbn, quantity, quantity))
    conn.commit()
    conn.close()


def get_all_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, author, isbn, quantity, available FROM books")
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()


def update_book_availability(book_id, change):
    """Increase or decrease available count by 'change' (can be negative)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE books SET available = available + ? WHERE id = ?", (change, book_id))
    conn.commit()
    conn.close()


# ---------------- MEMBER OPERATIONS ----------------

def add_member(name, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    conn.close()


def get_all_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM members")
    rows = cursor.fetchall()
    conn.close()
    return rows


# ---------------- ISSUE / RETURN OPERATIONS ----------------

def issue_book(book_id, member_id, issue_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO issued_books (book_id, member_id, issue_date, return_date)
        VALUES (?, ?, ?, NULL)
    """, (book_id, member_id, issue_date))
    conn.commit()
    conn.close()
    update_book_availability(book_id, -1)


def return_book(issue_id, book_id, return_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE issued_books SET return_date = ? WHERE id = ?", (return_date, issue_id))
    conn.commit()
    conn.close()
    update_book_availability(book_id, 1)


def get_active_issues():
    """Returns issued books that have not been returned yet, joined with book and member info."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT issued_books.id, books.title, members.name, issued_books.issue_date, issued_books.book_id
        FROM issued_books
        JOIN books ON issued_books.book_id = books.id
        JOIN members ON issued_books.member_id = members.id
        WHERE issued_books.return_date IS NULL
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows
