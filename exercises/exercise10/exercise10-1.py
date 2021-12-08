# 10.1 
# Make a program that asks the user for the last names of the people 
# and write the names given by the user to a file (you can decide the termination condition yourself).
# Then open the file for reading and print the contents of the file line by line to the console.
# Be aware of any exceptions that may be caused by handling the file.

import os.path

name = input("Enter last name: ")

path = os.path.expanduser("~/files-exercises")
if not os.path.exists(path): os.makedirs(path)
path += "/"

filename = "rollcall.txt"
roll = []

try:
    file = open(path + filename, "x")
except Exception as e:
    print("Failed to open file: " + filename)
finally:
    file.close()

try:
    file = open(path + filename, "a")
    file.writelines(roll.append(name))
except Exception as e:
    print("Failed to write file: " + filename)
finally:
    file.close()

#read lines from file
lines = [""]
try:
    file = open(path + filename, "r")
    lines = file.readlines()
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

print(lines)