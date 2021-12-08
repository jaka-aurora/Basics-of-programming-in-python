from book_add import add_book
from book_add import print_library

# main menu where user chooses activity and loop allows them to got back and forth
while True:

    print("Please enter a number to choose an option: ""\n" "Add new book to library -> enter 1" "\n" "List all books -> enter 2""\n""Leave interface -> enter 3")
    
    try:
        menu = int(input())
        if menu == 1:
            add_book()
        elif menu == 2:
            print_library()
        elif menu == 3:
            break
        else:
            pass
    except ValueError:
        print("Input must be a number!")
