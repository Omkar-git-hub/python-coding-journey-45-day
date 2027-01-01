"""
search_books_by_name.py

A simple utility to search for books by name from a JSON data file.
The JSON file is expected to contain a list of book objects, each
having at least a 'title' or 'name' field and optionally an 'author'.
"""

import json
import os
from typing import List, Dict, Any


def load_books(file_path: str = "data.json") -> List[Dict[str, Any]]:
    """
    Load books from a JSON file.

    Parameters
    ----------
    file_path : str, optional
        Path to the JSON file containing book data. Defaults to "data.json".

    Returns
    -------
    List[Dict[str, Any]]
        A list of book dictionaries. Returns an empty list if the file
        does not exist or is empty.
    """
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            # If the JSON is a dict with a key like "books", use that
            if isinstance(data, dict) and "books" in data:
                return data["books"]
    except (json.JSONDecodeError, OSError):
        pass

    return []


def get_book_title(book: Dict[str, Any]) -> str:
    """
    Retrieve the title of a book from a dictionary.

    Parameters
    ----------
    book : Dict[str, Any]
        The book dictionary.

    Returns
    -------
    str
        The title or name of the book. Returns an empty string if not found.
    """
    return book.get("title") or book.get("name") or ""


def search_books_by_name(name: str, books: List[Dict[str, Any]] | None = None) -> List[Dict[str, Any]]:
    """
    Search for books whose title contains the given name (case-insensitive).

    Parameters
    ----------
    name : str
        The search term.
    books : List[Dict[str, Any]] | None, optional
        A preloaded list of books. If None, the function will load from
        the default JSON file.

    Returns
    -------
    List[Dict[str, Any]]
        A list of matching book dictionaries.
    """
    if books is None:
        books = load_books()

    name_lower = name.lower()
    return [
        book
        for book in books
        if name_lower in get_book_title(book).lower()
    ]


def main() -> None:
    """
    Command-line interface for searching books by name.
    """
    books = load_books()
    if not books:
        print("No books found in the data file.")
        return

    search_term = input("Enter book name to search: ").strip()
    if not search_term:
        print("Search term cannot be empty.")
        return

    results = search_books_by_name(search_term, books)
    if results:
        print(f"\nFound {len(results)} matching book(s):")
        for idx, book in enumerate(results, start=1):
            title = get_book_title(book)
            author = book.get("author", "Unknown")
            print(f"{idx}. {title} by {author}")
    else:
        print("\nNo matching books found.")


if __name__ == "__main__":
    main()