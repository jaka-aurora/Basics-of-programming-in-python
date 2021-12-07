import pickle
from books import Book

filename = "library.dat"
book = [ ]

try:
    file = open(filename, "rb")
    book = pickle.load(file)
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

new_book = Book.book_add()
book.append(new_book)
# for item in book:
#     print(item)

try:
    file=open(filename, "ab")
    pickle.dump(book, file, pickle.HIGHEST_PROTOCOL)
except:
    print("Failed to write file:" + filename)
finally:
    file.close()

book.clear()

try:
    file = open(filename, "rb")
    book = pickle.load(file)
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

for item in book:
    print(item)

# print("Good job!")