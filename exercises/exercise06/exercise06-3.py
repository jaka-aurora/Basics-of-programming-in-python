# 6.3.
# Make a program that asks for the names of the students until the user provides a blank input. 
# The program then tells you how many names were given and displays them in a single line separated by commas.

students = []
while True:
    name = input("Enter student name: ")
    students.append(name)
    if not name:
        break
print("You added " + str(len(students)) + " names.")
print(*students, sep = ", ")


