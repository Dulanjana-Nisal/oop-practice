# Dander method in OOPs
class Books:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} {self.author}"

    def __gt__(self, anther):
        if self.pages > anther.pages or anther.pages < self.pages:
            return True
        else:
           return False
    
    def __lt__(self, anther):
        if self.pages < anther.pages or anther.pages > self.pages:
            return True
        else:
           return False

    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self, key):
        if key == 'title':
            return self.title
        if key == 'author':
            return self.author
    

books_1 = Books("Book title 1", "Jon done", 123)
books_2 = Books("Book title 2", "Chang Lee", 210)
books_3 = Books("Book title 3", "Dons Karmas", 324)
books_4 = Books("Book title 4", "Juke charlie", 80)

print(books_1)
print(books_2 < books_1) # for lt and gt dander methods
print("Jon" in books_1) #for  contains dander method
print(books_4['title'])
print(books_2['author'])