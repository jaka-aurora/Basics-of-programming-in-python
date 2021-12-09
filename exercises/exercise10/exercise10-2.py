# 10.2 
# Using an editor (such as Notepad), create a text file 'names.txt' 
# to which you add at least ten women's and ten men's first names.
# Make a program that reads the names from the above text file 
# and tells you how many names can be found and how many times each name occurs. 
# Sort the names alphabetically before printing.
# Also note any other exceptions that may be caused by handling the file.

from typing import Counter


filename = "names.txt"
names = [""]
try:
    file = open(filename, "rt")
    names = file.readlines()
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

sorted_names = sorted(names)
for name in sorted_names:
    print("{}".format(name.strip()))
    print(sorted_names.count(name))
c = Counter(sorted_names)
print(sum(c.values()))