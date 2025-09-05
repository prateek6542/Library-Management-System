import argparse
from auth import login
from cli import librarian_menu, member_menu


def main():
    parser = argparse.ArgumentParser(description="Library Management System")
    parser.add_argument("--data-dir", default="./data", help="Directory for CSV files")
    args = parser.parse_args()

    print("Welcome to the 📚 Library Management System")
    while True:
        print("\nLogin as:")
        print("1. Librarian")
        print("2. Member")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            session = login("librarian", data_dir=args.data_dir)
            if session:
                librarian_menu()
        elif choice == "2":
            session = login("member", data_dir=args.data_dir)
            if session:
                member_menu(session)
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()
