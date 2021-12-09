# 10.1 
# Make a program that asks the user for the last names of the people 
# and write the names given by the user to a file (you can decide the termination condition yourself).
# Then open the file for reading and print the contents of the file line by line to the console.
# Be aware of any exceptions that may be caused by handling the file.

give_name = input("Enter last name: ")
last_names = []

def append_name(a):
    last_names.append(a)
    return last_names

while True:
    append_name(give_name)
    filename = "lastnames.txt"
    try:
        file = open(filename, "w")
        file.writelines(last_names)
    except:
        print("Failed to write file: " + filename)
    finally:
        file.close()
        break

last_names.clear()

try:
    file = open(filename, "r")
    last_names = file.readlines()
except:
    print("Failed to read file: " + filename)
finally:
    file.close()

for name in last_names:
    print("{}".format(name.strip()))