# Aggregation in OOPs - always have independent class and parent should reference each child class there is "Has-a" relationship
class Library:
    def __init__(self, name):
        self.name = name
        self.books_list = [] # create object variable for use inside Library class for all calculation

    def add_books(self, books):
        self.books_list.append(books)

    def see_books(self):
        return [f"{book.title} by {book.author}" for book in self.books_list]

class Books:
    def __init__(self, title, author):
        self.title = title
        self.author = author

library = Library("Happy Reading Lib")

book_1 = Books("Book 1", "Dulanjana Nisal")
book_2 = Books("Book 2", "Kamala hettiarachchi")
book_3 = Books("Book 3", "Nimal Bandara")
book_4 = Books("Book 4", "Kasun Senarathne")
book_5 = Books("Book 5", "Amila Dasanayake")
book_6 = Books("Book 6", "Thejan Pushpakumara")

library.add_books(book_1)
library.add_books(book_2)
library.add_books(book_3)
library.add_books(book_4)
library.add_books(book_5)
library.add_books(book_6)

for books in library.see_books():
    print(books)

