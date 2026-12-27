"""
library.py

A simple Library class for managing a collection of books.

The implementation is intentionally lightweight and does not depend on any
external libraries. It provides basic functionality that is commonly used in
educational exercises and unit tests:

* Adding a book to the collection.
* Removing a book from the collection.
* Checking whether a book exists in the collection.
* Retrieving a list of all books.
* Standard container protocol support (len, iteration, containment).

A "book" is represented by any hashable object (commonly a string with the
title, but it could also be a tuple, a custom object, etc.). The class ensures
that duplicate entries are not added unless explicitly allowed by the caller.
"""

from __future__ import annotations
from typing import Iterable, List, Any


class Library:
    """
    Represents a collection of books.

    Attributes
    ----------
    books : List[Any]
        Internal list storing the books added to the library.
    """

    def __init__(self, initial_books: Iterable[Any] | None = None) -> None:
        """
        Initialise a Library instance.

        Parameters
        ----------
        initial_books : Iterable[Any] | None, optional
            An optional iterable of books to pre‑populate the library.
        """
        self._books: List[Any] = []
        if initial_books is not None:
            for book in initial_books:
                self.add_book(book)

    # --------------------------------------------------------------------- #
    # Container protocol helpers
    # --------------------------------------------------------------------- #
    def __len__(self) -> int:
        """Return the number of books in the library."""
        return len(self._books)

    def __iter__(self):
        """Iterate over the books in insertion order."""
        return iter(self._books)

    def __contains__(self, book: Any) -> bool:
        """Return True if *book* is present in the library."""
        return book in self._books

    def __repr__(self) -> str:
        """Official string representation."""
        return f"{self.__class__.__name__}({self._books!r})"

    # --------------------------------------------------------------------- #
    # Core functionality
    # --------------------------------------------------------------------- #
    def add_book(self, book: Any, allow_duplicate: bool = False) -> None:
        """
        Add *book* to the library.

        Parameters
        ----------
        book : Any
            The book to add. Must be hashable for duplicate detection.
        allow_duplicate : bool, default False
            If True, the same book can be added multiple times.
            If False (default), attempting to add a duplicate raises a
            ``ValueError``.
        """
        if not allow_duplicate and book in self._books:
            raise ValueError(f"The book {book!r} is already in the library.")
        self._books.append(book)

    def remove_book(self, book: Any) -> None:
        """
        Remove *book* from the library.

        Raises
        ------
        ValueError
            If the book is not present in the library.
        """
        try:
            self._books.remove(book)
        except ValueError as exc:
            raise ValueError(f"The book {book!r} is not in the library.") from exc

    def find_book(self, book: Any) -> bool:
        """
        Check whether *book* exists in the library.

        Returns
        -------
        bool
            True if the book is present, False otherwise.
        """
        return book in self._books

    def get_all_books(self) -> List[Any]:
        """
        Return a shallow copy of the internal book list.

        Returns
        -------
        List[Any]
            List containing all books currently stored in the library.
        """
        return list(self._books)

    # --------------------------------------------------------------------- #
    # Convenience methods
    # --------------------------------------------------------------------- #
    def clear(self) -> None:
        """Remove all books from the library."""
        self._books.clear()