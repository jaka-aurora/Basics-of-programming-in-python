# 10.2 
# Using an editor (such as Notepad), create a text file 'names.txt' 
# to which you add at least ten women's and ten men's first names.
# Make a program that reads the names from the above text file 
# and tells you how many names can be found and how many times each name occurs. 
# Sort the names alphabetically before printing.
# Also note any other exceptions that may be caused by handling the file.


f = open("~\files-exercises", "names.txt", "rt")
print(f.read()) 