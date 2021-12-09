# 9.4

from typing import SupportsIndex


def string():
    strings = ["a", "b", "c", "d", "e"] # Make a collection with 5 strings.
    ask1 = int(input("Where would you like to add a new entry? ")) # Ask the user index where in the table the user wants to enter new text.
    ask2 = input("What is the new entry? ") # Ask the user for the new text and put it in a table in the index provided by the user.
    # Repair the program so that it does not crash if the user enters an index that is outside the table.
    try:
        strings.pop(ask1)
        strings.insert(ask1,ask2)
    except IndexError:
        print("Position is out of range. Choose a number that is less or equal to 4.")
    return strings
print(string())