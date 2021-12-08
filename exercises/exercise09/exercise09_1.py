# 9.1

# Make a program where you try to change a value in the list that does not exist. 
# Start with a list of four elements and then try to change the fifth element. 
try:
    mylist = ["apple", "orange", "kiwi", "pear"]
    mylist[4] = "pineapple"

# Check what kind of exception you get. Repair the program so that it does not crash.
except IndexError:
    print("Wrong index used in accessing the list")

