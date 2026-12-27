import library

def display_available_books():
    """
    Prints the list of available books from the library.
    Each book is expected to be a dictionary with at least 'title', 'author', and 'available' keys.
    """
    # Retrieve the books list from the library module
    books = getattr(library, "books", [])
    # Filter books that are marked as available
    available_books = [book for book in books if book.get("available", False)]
    if not available_books:
        print("No books are currently available.")
        return
    for book in available_books:
        title = book.get("title", "Unknown Title")
        author = book.get("author", "Unknown Author")
        print(f"{title} by {author}")