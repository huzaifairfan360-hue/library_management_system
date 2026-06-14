"""
books_screen.py
Screen for adding, viewing, and deleting books in the library.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import database


class BooksScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#ffffff")
        self.controller = controller

        # Layout configuration for responsiveness
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        # ---------- Header ----------
        header = tk.Label(
            self, text="📖 Manage Books", font=("Helvetica", 18, "bold"),
            bg="#ffffff", fg="#1a3c5e"
        )
        header.grid(row=0, column=0, columnspan=4, pady=(20, 10))

        # ---------- Input Form ----------
        form_frame = tk.Frame(self, bg="#ffffff")
        form_frame.grid(row=1, column=0, columnspan=4, pady=10)

        tk.Label(form_frame, text="Title:", bg="#ffffff").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.title_entry = tk.Entry(form_frame, width=25)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Author:", bg="#ffffff").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.author_entry = tk.Entry(form_frame, width=25)
        self.author_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="ISBN:", bg="#ffffff").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.isbn_entry = tk.Entry(form_frame, width=25)
        self.isbn_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Quantity:", bg="#ffffff").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.quantity_entry = tk.Entry(form_frame, width=25)
        self.quantity_entry.grid(row=1, column=3, padx=5, pady=5)

        # ---------- Buttons ----------
        btn_frame = tk.Frame(self, bg="#ffffff")
        btn_frame.grid(row=2, column=0, columnspan=4, pady=10)

        add_btn = tk.Button(
            btn_frame, text="Add Book", bg="#2e86de", fg="white",
            width=15, command=self.add_book
        )
        add_btn.grid(row=0, column=0, padx=10)

        delete_btn = tk.Button(
            btn_frame, text="Delete Selected", bg="#e74c3c", fg="white",
            width=15, command=self.delete_book
        )
        delete_btn.grid(row=0, column=1, padx=10)

        refresh_btn = tk.Button(
            btn_frame, text="Refresh", bg="#95a5a6", fg="white",
            width=15, command=self.load_books
        )
        refresh_btn.grid(row=0, column=2, padx=10)

        back_btn = tk.Button(
            btn_frame, text="Back to Home", bg="#34495e", fg="white",
            width=15, command=lambda: controller.show_frame("HomeScreen")
        )
        back_btn.grid(row=0, column=3, padx=10)

        # ---------- Table (Treeview) ----------
        columns = ("ID", "Title", "Author", "ISBN", "Quantity", "Available")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=120)

        self.tree.grid(row=3, column=0, columnspan=4, sticky="nsew", padx=20, pady=10)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=3, column=4, sticky="ns")

        self.load_books()

    def add_book(self):
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        isbn = self.isbn_entry.get().strip()
        quantity = self.quantity_entry.get().strip()

        if not title or not author or not quantity:
            messagebox.showerror("Error", "Title, Author, and Quantity are required.")
            return

        try:
            quantity = int(quantity)
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number.")
            return

        try:
            database.add_book(title, author, isbn, quantity)
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return

        messagebox.showinfo("Success", "Book added successfully!")
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.isbn_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        self.load_books()

    def delete_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book to delete.")
            return

        item = self.tree.item(selected[0])
        book_id = item["values"][0]

        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this book?")
        if confirm:
            database.delete_book(book_id)
            self.load_books()

    def load_books(self):
        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Load fresh data
        for book in database.get_all_books():
            self.tree.insert("", tk.END, values=book)
