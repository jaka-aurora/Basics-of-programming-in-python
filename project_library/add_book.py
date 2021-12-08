# import os.path
# import pickle
# from books import Book

# path = os.path.expanduser("~/Library")
# if not os.path.exists(path): os.makedirs(path)
# path += "/"

from books import Book
books = []
# new_book = Book.book_add()
books.append(Book.book_add())

for b in books:
    print(b)

# filename = "books.dat"

# try:
#     file = open(path + filename, "wb")
#     pickle.dump(books, file, pickle.HIGHEST_PROTOCOL)
# except:
#     print("Failed to write file:" + filename)
# finally:
#     file.close()

# books.clear

# try:
#     file = open(path + filename, "rb")
#     books = pickle.load(file)
# except:
#     print("Failed to read file: " + filename)
# finally:
#     file.close()

# for book in books:
#     print(books)


