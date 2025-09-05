from datetime import date, timedelta
import os
from storage import read_csv, write_csv

DATA_DIR = "./data"
BOOKS_FILE = os.path.join(DATA_DIR, "books.csv")
LOANS_FILE = os.path.join(DATA_DIR, "loans.csv")


def add_book(isbn: str, title: str, author: str, copies: int, data_dir=DATA_DIR):
    filepath = os.path.join(data_dir, "books.csv")
    books = read_csv(filepath)

    # Check for duplicate ISBN
    for b in books:
        if b["ISBN"] == isbn:
            raise ValueError("Book with this ISBN already exists!")

    books.append({
        "ISBN": isbn,
        "Title": title,
        "Author": author,
        "CopiesTotal": str(copies),
        "CopiesAvailable": str(copies),
    })

    write_csv(filepath, ["ISBN", "Title", "Author", "CopiesTotal", "CopiesAvailable"], books)
    print(f"✅ Book '{title}' added successfully!")


def remove_book(isbn: str, data_dir=DATA_DIR):
    filepath = os.path.join(data_dir, "books.csv")
    books = read_csv(filepath)
    updated = [b for b in books if b["ISBN"] != isbn]
    if len(books) == len(updated):
        raise ValueError("Book not found!")
    write_csv(filepath, ["ISBN", "Title", "Author", "CopiesTotal", "CopiesAvailable"], updated)
    print("✅ Book removed successfully!")


def search_books(keyword: str, data_dir=DATA_DIR):
    filepath = os.path.join(data_dir, "books.csv")
    books = read_csv(filepath)
    return [b for b in books if keyword.lower() in b["Title"].lower() or keyword.lower() in b["Author"].lower()]


def issue_book(loan_id: str, member_id: str, isbn: str, data_dir=DATA_DIR):
    books_path = os.path.join(data_dir, "books.csv")
    loans_path = os.path.join(data_dir, "loans.csv")

    books = read_csv(books_path)
    loans = read_csv(loans_path)

    for b in books:
        if b["ISBN"] == isbn:
            if int(b["CopiesAvailable"]) <= 0:
                raise ValueError("No copies available!")
            b["CopiesAvailable"] = str(int(b["CopiesAvailable"]) - 1)

            issue_date = date.today()
            due_date = issue_date + timedelta(days=14)

            loans.append({
                "LoanID": loan_id,
                "MemberID": member_id,
                "ISBN": isbn,
                "IssueDate": str(issue_date),
                "DueDate": str(due_date),
                "ReturnDate": ""
            })

            write_csv(books_path, ["ISBN", "Title", "Author", "CopiesTotal", "CopiesAvailable"], books)
            write_csv(loans_path, ["LoanID", "MemberID", "ISBN", "IssueDate", "DueDate", "ReturnDate"], loans)
            print("✅ Book issued successfully!")
            return
    raise ValueError("Invalid ISBN!")


def return_book(loan_id: str, data_dir=DATA_DIR):
    books_path = os.path.join(data_dir, "books.csv")
    loans_path = os.path.join(data_dir, "loans.csv")

    books = read_csv(books_path)
    loans = read_csv(loans_path)

    for loan in loans:
        if loan["LoanID"] == loan_id and loan["ReturnDate"] == "":
            loan["ReturnDate"] = str(date.today())

            for b in books:
                if b["ISBN"] == loan["ISBN"]:
                    b["CopiesAvailable"] = str(int(b["CopiesAvailable"]) + 1)

            write_csv(books_path, ["ISBN", "Title", "Author", "CopiesTotal", "CopiesAvailable"], books)
            write_csv(loans_path, ["LoanID", "MemberID", "ISBN", "IssueDate", "DueDate", "ReturnDate"], loans)
            print("✅ Book returned successfully!")
            return
    raise ValueError("Loan not found or already returned!")


def view_overdue(data_dir=DATA_DIR):
    loans_path = os.path.join(data_dir, "loans.csv")
    loans = read_csv(loans_path)
    today = date.today()
    overdue = [l for l in loans if l["ReturnDate"] == "" and date.fromisoformat(l["DueDate"]) < today]
    return overdue


def member_loans(member_id: str, data_dir=DATA_DIR):
    loans_path = os.path.join(data_dir, "loans.csv")
    loans = read_csv(loans_path)
    return [l for l in loans if l["MemberID"] == member_id]
