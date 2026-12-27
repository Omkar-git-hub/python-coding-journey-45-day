import json
import os
import sys
from typing import Any, Dict, List


def _load_books(file_path: str) -> List[Dict[str, Any]]:
    """Load the list of books from a JSON file.

    The JSON file is expected to contain a list of dictionaries, each
    representing a book. If the file does not exist or is empty, an empty
    list is returned.

    Args:
        file_path: Path to the JSON file.

    Returns:
        A list of book dictionaries.
    """
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            if isinstance(data, list):
                return data
            # If the JSON root is not a list, treat it as empty.
            return []
        except json.JSONDecodeError:
            # Corrupt or empty file – treat as no books.
            return []


def _save_books(books: List[Dict[str, Any]], file_path: str) -> None:
    """Persist the list of books back to the JSON file.

    Args:
        books: List of book dictionaries to write.
        file_path: Destination JSON file.
    """
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4, ensure_ascii=False)


def borrow_book(book_id: int, borrower_name: str, file_path: str = "data.json") -> bool:
    """Mark a book as borrowed.

    The function looks for a book with the given ``book_id`` in the JSON
    file located at ``file_path``. If the book exists and is currently
    available, it updates the book's record to indicate it is no longer
    available and records the ``borrower_name``.

    Args:
        book_id: The unique identifier of the book to borrow.
        borrower_name: Name of the person borrowing the book.
        file_path: Path to the JSON file storing book data.

    Returns:
        ``True`` if the operation succeeded (book was found and was
        available), otherwise ``False``.
    """
    books = _load_books(file_path)

    for book in books:
        # Accept both integer and string representations of the ID.
        if str(book.get("id")) == str(book_id):
            if book.get("available", True):
                book["available"] = False
                book["borrower"] = borrower_name
                _save_books(books, file_path)
                return True
            # Book exists but is already borrowed.
            return False

    # No matching book found.
    return False


def _print_usage() -> None:
    prog = os.path.basename(sys.argv[0])
    print(f"Usage: {prog} <book_id> <borrower_name> [data_file]")
    print("\nExample:")
    print(f"  {prog} 42 \"Alice Johnson\" books.json")


def main() -> None:
    """Command‑line entry point.

    Expected arguments:
        1. ``book_id`` – integer or string identifier of the book.
        2. ``borrower_name`` – name of the person borrowing the book.
        3. Optional ``data_file`` – path to the JSON file (defaults to
           ``data.json``).
    """
    if len(sys.argv) < 3:
        _print_usage()
        sys.exit(1)

    book_id_arg = sys.argv[1]
    borrower_name = sys.argv[2]
    data_file = sys.argv[3] if len(sys.argv) > 3 else "data.json"

    try:
        book_id = int(book_id_arg)
    except ValueError:
        # Allow non‑numeric IDs; keep the original string.
        book_id = book_id_arg

    success = borrow_book(book_id, borrower_name, data_file)

    if success:
        print(f"Book {book_id} successfully borrowed by {borrower_name}.")
    else:
        print(f"Unable to borrow book {book_id}. It may not exist or is already borrowed.")


if __name__ == "__main__":
    main()