from genericpath import isfile
import os.path
import pickle

def new_book():
    name = input("Enter the book title: ")
    author = input("Enter the book author: ")
    year = input("Enter publishing year: ")
    isbn = input("Enter book ISBN: ")
    while True:
        new_book = (name, author, year, isbn)
        booklist = []
        if new_book:
            booklist.append(new_book)
        

print(new_book())

# filename = "test.dat"

# try:
#     file=open(filename, "ab")
#     pickle.dump(booklist, file, pickle.HIGHEST_PROTOCOL)
# except:
#     print("Failed to write file:" + filename)
# finally:
#     file.close()

# booklist.clear()

# try:
#     file = open(filename, "rb")
#     books = pickle.load(file)
# except:
#     print("Failed to read file: " + filename)
# finally:
#     file.close()

# for item in books:
#     print(item)



    