import bcrypt
from datetime import date
from storage import read_csv, write_csv
import os

DATA_DIR = "./data"
MEMBERS_FILE = os.path.join(DATA_DIR, "members.csv")


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def register_member(member_id: str, name: str, password: str, email: str, data_dir=DATA_DIR):
    filepath = os.path.join(data_dir, "members.csv")
    members = read_csv(filepath)

    for m in members:
        if m["MemberID"] == member_id:
            raise ValueError("Member ID already exists!")

    members.append({
        "MemberID": member_id,
        "Name": name,
        "PasswordHash": hash_password(password),
        "Email": email,
        "JoinDate": str(date.today())
    })

    write_csv(filepath, ["MemberID", "Name", "PasswordHash", "Email", "JoinDate"], members)
    print(f"✅ Member '{name}' registered successfully!")


def login(role: str, data_dir=DATA_DIR):
    if role == "librarian":
        username = input("Enter librarian username: ")
        password = input("Enter librarian password: ")
        if username == "admin" and password == "admin123":
            return {"role": "librarian", "name": "Admin"}
        else:
            print("❌ Invalid librarian credentials")
            return None
    else:

        member_id = input("Enter Member ID: ")
        password = input("Enter Password: ")

        filepath = os.path.join(data_dir, "members.csv")
        members = read_csv(filepath)
        for m in members:
            if m["MemberID"] == member_id and check_password(password, m["PasswordHash"]):
                print(f"✅ Welcome {m['Name']}!")
                return {"role": "member", "member_id": member_id, "name": m["Name"]}
        print("❌ Invalid MemberID or Password")
        return None
