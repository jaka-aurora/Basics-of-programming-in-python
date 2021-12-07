class Book:

    def __init__(self, name = "", author = "", year = 0, isbn = 0):
        self.name = name
        self.author = author
        self.year = year
        self.isbn = isbn

    def __str__(self):
       return "Name: " + self.name + ", Author: " + self.author + ", Published: " + str(self.year) + ", ISBN: " + str(self.isbn)
    
    def book_add():
        info = input("Please enter the book details at the prompts or type exit at any time to "
                    "exit the program. Press enter to continue: ")
        while True:
            name = input("Enter the book title: ")
            if name == 'exit':
                break
            else:
                while name:
                    author = input("Enter the book author: ")
                    if author == 'exit':
                        break
                    else:
                        while author:
                            year = input("Enter publishing year: ")
                            while year:
                                if year == 'exit':
                                    break
                                else:
                                    while year:
                                        isbn = input("Enter book ISBN: ")
                                        while isbn:
                                            if isbn == 'exit':
                                                break
                                            else:
                                                return Book(name, author, year, isbn)
