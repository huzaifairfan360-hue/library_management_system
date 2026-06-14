"""
main.py
Entry point for the Library Management System.
Sets up the main window and handles navigation between screens
using a container frame approach (multi-window/multi-screen Tkinter app).
"""

import tkinter as tk
import database
from home_screen import HomeScreen
from books_screen import BooksScreen
from issue_screen import IssueScreen


class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Library Management System")
        self.geometry("900x600")
        self.minsize(700, 500)

        # Container frame that holds all screens
        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        # Initialize all screens
        for ScreenClass in (HomeScreen, BooksScreen, IssueScreen):
            screen_name = ScreenClass.__name__
            frame = ScreenClass(parent=container, controller=self)
            self.frames[screen_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomeScreen")

    def show_frame(self, screen_name):
        """Raise the given frame to the top, refreshing data if needed."""
        frame = self.frames[screen_name]

        # Refresh data when navigating to data-driven screens
        if hasattr(frame, "load_books"):
            frame.load_books()
        if hasattr(frame, "load_issues"):
            frame.load_issues()

        frame.tkraise()


if __name__ == "__main__":
    database.init_db()
    app = LibraryApp()
    app.mainloop()
