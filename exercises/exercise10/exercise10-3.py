# 10.3 
# Make a program that asks the user for numbers (either an integer or a floating point number) 
# and save the integers in a different file than the floating point numbers.
# The application should be terminated if the user does not enter an integer or a floating point number.
# Use a text editor to check the contents of the files.

import os.path

path = os.path.expanduser("~/files-example")
if not os.path.exists(path): os.makedirs(path)
path += "/"

filename = "numbers.txt"
lines = []
try:
    file = open(path + filename, "w")
    file.writelines(lines)
except Exception as e:
    print("Failed to write file: " + filename)
finally:
    file.close()
