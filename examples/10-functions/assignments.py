# Lesson Assignment 1
# Read two numbers from the user (use input function).
# Use the sum function presented earlier to calculate the sum of the given numbers.
# Print the amount to the console

from functions import sum

number1 = int(input("Please write a number: "))
number2 = int(input("Please write another number: "))
print("This is the result: ", sum(number1, number2))


# Lesson assignment 2
# Make a new function that takes two parameters, first name and last name (firstname, lastname).
# The task of the function is to return a string that contains the first name and last name in the return string, separated by a space.
# Call your new function and print the string it returns to the console.

def name(first, last):
    return first + " " + last

fullname = name("Jaka", "Niko")
print("This is", fullname)