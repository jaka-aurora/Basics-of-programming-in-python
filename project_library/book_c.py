# creates Book class to store book information
class Book:
    def __init__(self, name = "", author = "", year = 0, isbn = 0):
        self.name = name
        self.author = author
        self.year = year
        self.isbn = isbn
    def __str__(self):
        return "Name: " + self.name + ", Author: " + self.author + ", Published: " + str(self.year) + ", ISBN: " + str(self.isbn)