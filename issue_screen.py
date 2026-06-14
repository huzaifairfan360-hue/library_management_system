"""
issue_screen.py
Screen for issuing books to members and processing returns.
Also allows adding new members.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import database


class IssueScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#ffffff")
        self.controller = controller

        self.grid_rowconfigure(4, weight=1)
        for c in range(4):
            self.grid_columnconfigure(c, weight=1)

        # ---------- Header ----------
        header = tk.Label(
            self, text="🔄 Issue / Return Books", font=("Helvetica", 18, "bold"),
            bg="#ffffff", fg="#1a3c5e"
        )
        header.grid(row=0, column=0, columnspan=4, pady=(20, 10))

        # ---------- Add Member Form ----------
        member_frame = tk.LabelFrame(self, text="Add New Member", bg="#ffffff", padx=10, pady=10)
        member_frame.grid(row=1, column=0, columnspan=4, padx=20, pady=10, sticky="ew")

        tk.Label(member_frame, text="Name:", bg="#ffffff").grid(row=0, column=0, padx=5, pady=5)
        self.member_name_entry = tk.Entry(member_frame, width=20)
        self.member_name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(member_frame, text="Email:", bg="#ffffff").grid(row=0, column=2, padx=5, pady=5)
        self.member_email_entry = tk.Entry(member_frame, width=20)
        self.member_email_entry.grid(row=0, column=3, padx=5, pady=5)

        add_member_btn = tk.Button(
            member_frame, text="Add Member", bg="#2e86de", fg="white",
            command=self.add_member
        )
        add_member_btn.grid(row=0, column=4, padx=10)

        # ---------- Issue Book Form ----------
        issue_frame = tk.LabelFrame(self, text="Issue a Book", bg="#ffffff", padx=10, pady=10)
        issue_frame.grid(row=2, column=0, columnspan=4, padx=20, pady=10, sticky="ew")

        tk.Label(issue_frame, text="Book ID:", bg="#ffffff").grid(row=0, column=0, padx=5, pady=5)
        self.book_id_entry = tk.Entry(issue_frame, width=10)
        self.book_id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(issue_frame, text="Member ID:", bg="#ffffff").grid(row=0, column=2, padx=5, pady=5)
        self.member_id_entry = tk.Entry(issue_frame, width=10)
        self.member_id_entry.grid(row=0, column=3, padx=5, pady=5)

        issue_btn = tk.Button(
            issue_frame, text="Issue Book", bg="#10ac84", fg="white",
            command=self.issue_book
        )
        issue_btn.grid(row=0, column=4, padx=10)

        # ---------- Buttons ----------
        btn_frame = tk.Frame(self, bg="#ffffff")
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)

        return_btn = tk.Button(
            btn_frame, text="Return Selected", bg="#e67e22", fg="white",
            width=15, command=self.return_book
        )
        return_btn.grid(row=0, column=0, padx=10)

        refresh_btn = tk.Button(
            btn_frame, text="Refresh", bg="#95a5a6", fg="white",
            width=15, command=self.load_issues
        )
        refresh_btn.grid(row=0, column=1, padx=10)

        back_btn = tk.Button(
            btn_frame, text="Back to Home", bg="#34495e", fg="white",
            width=15, command=lambda: controller.show_frame("HomeScreen")
        )
        back_btn.grid(row=0, column=2, padx=10)

        # ---------- Active Issues Table ----------
        columns = ("Issue ID", "Book Title", "Member Name", "Issue Date", "Book ID")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=130)

        self.tree.grid(row=4, column=0, columnspan=4, sticky="nsew", padx=20, pady=10)

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=4, column=4, sticky="ns")

        self.load_issues()

    def add_member(self):
        name = self.member_name_entry.get().strip()
        email = self.member_email_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Member name is required.")
            return

        try:
            database.add_member(name, email)
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return

        messagebox.showinfo("Success", "Member added successfully!")
        self.member_name_entry.delete(0, tk.END)
        self.member_email_entry.delete(0, tk.END)

    def issue_book(self):
        book_id = self.book_id_entry.get().strip()
        member_id = self.member_id_entry.get().strip()

        if not book_id or not member_id:
            messagebox.showerror("Error", "Book ID and Member ID are required.")
            return

        try:
            book_id = int(book_id)
            member_id = int(member_id)
        except ValueError:
            messagebox.showerror("Error", "IDs must be numeric.")
            return

        # Check book availability
        books = database.get_all_books()
        book = next((b for b in books if b[0] == book_id), None)

        if book is None:
            messagebox.showerror("Error", "Book ID not found.")
            return

        if book[5] <= 0:  # available count
            messagebox.showerror("Error", "No copies available for this book.")
            return

        issue_date = date.today().isoformat()
        database.issue_book(book_id, member_id, issue_date)

        messagebox.showinfo("Success", "Book issued successfully!")
        self.book_id_entry.delete(0, tk.END)
        self.member_id_entry.delete(0, tk.END)
        self.load_issues()

    def return_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an issued book to return.")
            return

        item = self.tree.item(selected[0])
        issue_id = item["values"][0]
        book_id = item["values"][4]

        return_date = date.today().isoformat()
        database.return_book(issue_id, book_id, return_date)

        messagebox.showinfo("Success", "Book returned successfully!")
        self.load_issues()

    def load_issues(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for issue in database.get_active_issues():
            self.tree.insert("", tk.END, values=issue)
