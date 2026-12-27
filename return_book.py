import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"books": [], "borrowed": []}
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            if "books" not in data:
                data["books"] = []
            if "borrowed" not in data:
                data["borrowed"] = []
            return data
    except (json.JSONDecodeError, IOError):
        return {"books": [], "borrowed": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def return_book(book_id):
    data = load_data()
    books = data.get("books", [])
    borrowed = data.get("borrowed", [])

    book_to_return = None
    for book in books:
        if book.get("id") == book_id:
            book_to_return = book
            break

    if book_to_return is None:
        return {"success": False, "message": "Book not found."}

    if book_to_return.get("status") != "borrowed":
        return {"success": False, "message": "Book is not currently borrowed."}

    book_to_return["status"] = "available"

    for i, record in enumerate(borrowed):
        if record.get("book_id") == book_id:
            borrowed.pop(i)
            break

    save_data(data)
    return {"success": True, "message": "Book returned successfully."}


if __name__ == "__main__":
    result = return_book(1)
    print(result["message"])