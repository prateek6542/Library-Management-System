from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Book:
    ISBN: str
    Title: str
    Author: str
    CopiesTotal: int
    CopiesAvailable: int


@dataclass
class Member:
    MemberID: str
    Name: str
    PasswordHash: str   # store hashed password, not plaintext
    Email: str
    JoinDate: date


@dataclass
class Loan:
    LoanID: str
    MemberID: str
    ISBN: str
    IssueDate: date
    DueDate: date
    ReturnDate: Optional[date] = None  # None until returned
