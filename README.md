# 📚 Library Management System (LMS)

A simple **command-line Library Management System (LMS)** built with **Python**.  
This project allows librarians to manage books and members to borrow/return books, with data stored in **CSV files** for persistence.  

---

## 🚀 Features

### 👨‍🏫 Librarian
- Add new books  
- Remove existing books  
- Issue books to members  
- Return issued books  
- View all borrowed/overdue books  

### 👤 Member
- Login with credentials  
- Search catalogue (title/author)  
- Borrow available books  
- Return issued books  
- View your active loans  

---

## 🛠️ Technologies Used
- **Python 3.10+**  
- **CSV for data storage**  
- **bcrypt** for password hashing  
- **pytest** for testing  

---

## 📂 Project Structure
lms project/
│
├── auth.py # Handles login functionality
├── cli.py # Command-line menus for librarian & member
├── logic.py # Core business logic (add, issue, return, search, overdue)
├── storage.py # CSV file read/write utilities
├── models.py # Dataclasses for Book, Member, Loan
├── main.py # Entry point of the application
│
├── data/ # Stores CSV files
│ ├── books.csv
│ ├── members.csv
│ └── loans.csv
│
└── tests/ # Pytest unit tests
└── test_issue_return.py


## ⚡ Installation & Setup

### Step 1: Clone the repository

git clone https://github.com/yourusername/library-management-system.git
cd library-management-system

### Step 2: Create and activate a virtual environment
python -m venv venv
# On Linux/Mac
source venv/bin/activate
# On Windows
venv\Scripts\activate

### Step 3: Install dependencies
pip install -r requirements.txt

### ▶️ Running the Project
python main.py --data-dir ./data

### 🧪 Running Tests
pytest

## 📊 Data Files

books.csv → stores book information (ISBN, Title, Author, CopiesTotal, CopiesAvailable)

members.csv → stores member details (MemberID, Name, PasswordHash, Email, JoinDate)

loans.csv → stores loan records (LoanID, MemberID, ISBN, IssueDate, DueDate, ReturnDate)

## 📝 Future Enhancements

Add search & filter options for books

Add email reminders for overdue loans

Replace CSV with SQLite/PostgreSQL for scalability

Add a web UI (Django/React)
