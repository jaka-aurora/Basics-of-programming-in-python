class Book:

    def __init__(self, name = "", author = "", year = 0, isbn = 0):
        self.name = name
        self.author = author
        self.year = year
        self.isbn = isbn

    def __str__(self):
       return "Name: " + self.name + ", Author: " + self.author + ", Published: " + str(self.year) + ", ISBN: " + str(self.isbn)

book1 = Book("Earth", "Joni Joninen", 2020, 123456789)

ask_1 = input("Search a book by name: ")

def search(ask_1)
    

# PROVJERI KAKO FORMATIRATI STRING NA UDEMY TECAJU    

print(ask_1)
