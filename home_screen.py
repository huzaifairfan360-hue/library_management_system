"""
home_screen.py
The home/landing screen with navigation buttons to other modules.
"""

import tkinter as tk
from tkinter import font


class HomeScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f4f8")
        self.controller = controller

        title_font = font.Font(family="Helvetica", size=22, weight="bold")
        btn_font = font.Font(family="Helvetica", size=12)

        # Configure grid for responsiveness
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=2)
        self.grid_columnconfigure(0, weight=1)

        title = tk.Label(
            self, text="📚 Library Management System",
            font=title_font, bg="#f0f4f8", fg="#1a3c5e"
        )
        title.grid(row=0, column=0, pady=(40, 10), sticky="n")

        subtitle = tk.Label(
            self, text="Manage books, members, and book issuing/returns",
            font=("Helvetica", 11), bg="#f0f4f8", fg="#555"
        )
        subtitle.grid(row=1, column=0, pady=(0, 30))

        btn_books = tk.Button(
            self, text="📖 Manage Books", font=btn_font, width=25, height=2,
            bg="#2e86de", fg="white", relief="flat", cursor="hand2",
            command=lambda: controller.show_frame("BooksScreen")
        )
        btn_books.grid(row=2, column=0, pady=10)

        btn_issue = tk.Button(
            self, text="🔄 Issue / Return Books", font=btn_font, width=25, height=2,
            bg="#10ac84", fg="white", relief="flat", cursor="hand2",
            command=lambda: controller.show_frame("IssueScreen")
        )
        btn_issue.grid(row=3, column=0, pady=10)

        footer = tk.Label(
            self, text="Final Term Project - OSSD (CLO 4)",
            font=("Helvetica", 9), bg="#f0f4f8", fg="#999"
        )
        footer.grid(row=4, column=0, sticky="s", pady=20)
