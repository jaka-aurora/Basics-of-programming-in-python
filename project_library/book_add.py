from book_c import Book
import pickle

#function to collect information for Book class
def input_book_info():
    try:
        name = str(input("Enter the book title: "))
        author = str(input("Enter the book author: "))
        year = int(input("Enter publishing year: "))
        isbn = int(input("Enter book ISBN: "))
        if name == "" or author == "" or year == 0 or isbn == 0:
            print("You did not enter all information. Please try again.")
        else:
            return Book(name = name, author = author, year = year, isbn = isbn)
    except ValueError:
        print("Incorrect input. Please try again.")

#function to create the library collection if it doesn't exists and write new book into a library file
def save_book(book = Book):
    try:
        library = load_library()
    except UnboundLocalError:
        library = []

    library.append(book)
    filename = "library.dat"
    try:
        file = open(filename, "wb")
        pickle.dump(library, file, pickle.HIGHEST_PROTOCOL)
    except:
        print("Failed to write file:" + filename)
    finally:
        file.close()

# load the book back from the library file
def load_library():
    filename = "library.dat"
    try:
        file = open(filename, "rb")
        library = pickle.load(file)
    except FileNotFoundError:
        pass
    except:
        print("Failed to read file: " + filename)
    finally:
        file.close()
    return library

# see all books saved to the library file
def print_library():
    try:
        library = load_library()
        for book in library:
            print(book)
    except UnboundLocalError:
        print("Library is empty. Please add books.")

# allows user input to create new book and save it to library
def add_book():
    book = input_book_info()
    save_book(book)
    print("Book added!")