class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        if isinstance(book, Book):
            self.books.append(book)
            return True
        return False

    def remove_book(self, isbn):
        for i, book in enumerate(self.books):
            if book.isbn == isbn:
                self.books.pop(i)
                return True
        return False

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def list_books(self):
        return self.books.copy()

    def __str__(self):
        return f"Library: {self.name} with {len(self.books)} books"

if __name__ == "__main__":
    lib = Library("Central Library")
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565")
    book2 = Book("1984", "George Orwell", "9780451524935")
    
    lib.add_book(book1)
    lib.add_book(book2)
    
    print(lib)
    print("Books in library:")
    for book in lib.list_books():
        print(f" - {book}")