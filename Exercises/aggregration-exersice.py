class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Library:
    def __init__(self, name):
        self.name = name
        # 1. Initialize an empty list called 'books' to store Book objects
        self.books = []

    # 2. Create a method 'add_book(self, book)' that adds a Book to self.books
    def add_book(self, book):
        self.books.append(book)


    # 3. Create a method 'list_books(self)' that prints:
    # "Books in [self.name]:" followed by "- [title] by [author]" for each book
    def list_books(self):
        for book in self.books:
            print(f"Books in {self.name}: followed by - {book.title} by {book.author}")


# Test your code:
b1 = Book("1984", "George Orwell")
b2 = Book("The Hobbit", "J.R.R. Tolkien")

city_library = Library("City Library")
city_library.add_book(b1)
city_library.add_book(b2)

city_library.list_books()


# Final output

# Books in City Library: followed by - 1984 by George Orwell
# Books in City Library: followed by - The Hobbit by J.R.R. Tolkien
