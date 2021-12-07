import pickle
from add_book import books
from add_book import filename
from add_book import path

try:
    file = open(path + filename, "rb")
    books = pickle.load(file)
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

print(books)
