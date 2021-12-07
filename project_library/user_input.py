def book_add():

    info = input("Please enter the book details at the prompts or type exit at any time to "
                 "exit the program. Press enter to continue: ")
    while True:
        name = str(input("Enter the book title: "))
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
                                            return ("New book has been added: " + name + " " + author + " " + year + " " + isbn + ".")

print(book_add())
