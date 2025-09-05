from auth import register_member, login
from logic import add_book, remove_book, issue_book, return_book, search_books, view_overdue, member_loans


def librarian_menu():
    while True:
        print("\n📚 Librarian Menu")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Register Member")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Overdue Loans")
        print("7. Logout")

        choice = input("Enter choice: ")
        if choice == "1":
            isbn = input("ISBN: ")
            title = input("Title: ")
            author = input("Author: ")
            copies = int(input("Copies: "))
            add_book(isbn, title, author, copies)
        elif choice == "2":
            isbn = input("ISBN to remove: ")
            remove_book(isbn)
        elif choice == "3":
            member_id = input("Member ID: ")
            name = input("Name: ")
            password = input("Password: ")
            email = input("Email: ")
            register_member(member_id, name, password, email)
        elif choice == "4":
            loan_id = input("Loan ID: ")
            member_id = input("Member ID: ")
            isbn = input("Book ISBN: ")
            issue_book(loan_id, member_id, isbn)
        elif choice == "5":
            loan_id = input("Loan ID to return: ")
            return_book(loan_id)
        elif choice == "6":
            overdue = view_overdue()
            if overdue:
                print("Overdue Loans:")
                for l in overdue:
                    print(l)
            else:
                print("No overdue loans.")
        elif choice == "7":
            break
        else:
            print("❌ Invalid choice!")


def member_menu(session):
    while True:
        print(f"\n👤 Member Menu ({session['name']})")
        print("1. Search Catalogue")
        print("2. Borrow Book")
        print("3. My Loans")
        print("4. Logout")

        choice = input("Enter choice: ")
        if choice == "1":
            keyword = input("Enter keyword: ")
            results = search_books(keyword)
            for r in results:
                print(r)
        elif choice == "2":
            loan_id = input("Loan ID: ")
            isbn = input("Book ISBN: ")
            issue_book(loan_id, session["member_id"], isbn)
        elif choice == "3":
            loans = member_loans(session["member_id"])
            for l in loans:
                print(l)
        elif choice == "4":
            break
        else:
            print("❌ Invalid choice!")
