import pytest
from logic import add_book, issue_book, return_book
from storage import write_books, write_loans, read_books, read_loans


@pytest.fixture(autouse=True)
def clear_data():
    # Reset test data before each test
    write_books([])
    write_loans([])


def test_add_book():
    assert add_book("123", "Test Book", "Author A", 3)
    books = read_books()
    assert len(books) == 1
    assert books[0]["title"] == "Test Book"


def test_issue_book():
    add_book("123", "Test Book", "Author A", 3)
    success, due_date = issue_book("123", "User1")
    assert success
    assert due_date is not None
    books = read_books()
    assert books[0]["copies"] == "2"


def test_return_book():
    add_book("123", "Test Book", "Author A", 3)
    issue_book("123", "User1")
    success = return_book("123", "User1")
    assert success
    books = read_books()
    assert books[0]["copies"] == "3"
