# 📚 Library Management System (Tkinter + SQLite)

A collaborative GUI-based Library Management System built with **Python Tkinter** for the frontend and **SQLite** for data persistence. This project was developed as part of the OSSD (Open Source Software Development) Final Term Project, focusing on Git/GitHub-based collaborative workflows.

## ✨ Features

- **Home Screen** — Navigation hub to access all modules
- **Manage Books** — Add, view, and delete books from the library catalog
- **Issue / Return Books** — Add members, issue books to members, and process returns
- Responsive layouts using Tkinter `grid` geometry manager
- Persistent storage using SQLite (`library.db`, created automatically on first run)

## 🛠️ Tools & Technologies

- **Frontend:** Python Tkinter
- **Backend / Storage:** SQLite3
- **Version Control:** Git
- **Hosting:** GitHub

## 🚀 Setup & Running the App

### Prerequisites
- Python 3.8+ (Tkinter and sqlite3 are included in the standard library)

### Steps
```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# Run the application
python main.py
```

The SQLite database (`library.db`) will be created automatically in the project directory on first run.

## 📁 Project Structure

```
library_app/
├── main.py            # Entry point, handles navigation between screens
├── database.py        # All SQLite database operations
├── home_screen.py      # Home/navigation screen
├── books_screen.py     # Add/view/delete books screen
├── issue_screen.py     # Issue/return books + manage members screen
└── README.md
```

## 🖼️ Screenshots

*(Add screenshots or GIFs of each screen here)*

## 👥 Contribution Credits

| Member | Role | Contribution |
|--------|------|---------------|
| Name 1 | Group Lead | Project setup, README, coordination |
| Name 2 | Developer | Home screen + navigation |
| Name 3 | Developer | Books management screen |
| Name 4 | Developer | Issue/Return screen |
| Name 5 | Developer | Database design + testing |

## 🔗 Major PRs & Issues

- (Add links to your major Pull Requests and Issues here)

## 🗄️ Backend Explanation

The app uses **SQLite** with three tables:
- `books` — stores book details (title, author, ISBN, quantity, available copies)
- `members` — stores library member details
- `issued_books` — tracks which books are issued to which members, with issue/return dates

All database logic is isolated in `database.py`, making it easy to swap to another backend (MySQL, Firebase, etc.) if needed.
