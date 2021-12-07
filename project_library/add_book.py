import os.path
import pickle
from books import Book

path = os.path.expanduser("~/Library")
if not os.path.exists(path): os.makedirs(path)
path += "/"

books = []
new_book = Book.book_add()
books.append(new_book)

filename = "books.dat"

try:
    file = open(path + filename, "wb")
    pickle.dump(books, file, pickle.HIGHEST_PROTOCOL)
except:
    print("Failed to write file:" + filename)
finally:
    file.close()

books.clear



