# 9.4

def string():
    strings = ["a", "b", "c", "d", "e"] # Make a collection with 5 strings.
    ask1 = int(input("Where would you like to add a new entry? ")) # Ask the user index where in the table the user wants to enter new text.
    ask2 = input("What is the new entry? ") # Ask the user for the new text and put it in a table in the index provided by the user.
    # Repair the program so that it does not crash if the user enters an index that is outside the table.
    strings.insert(ask1,ask2)
    if ask1 > 5:
        return "Index value is invalid. Please enter a new number." # Tell the user if the index is not valid and ask to enter it again.
    # Print the contents of the table.
    else:
        return strings
print(string())