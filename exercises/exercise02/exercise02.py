# Create a program that declares a variable the stores persons height in full centimeters. 
# Print the value of the variable into the console.
 
height = input("Enter your height in cm: ")
number = int(height)
print("Your height is", number)

# Create a program that asks two integer numbers from the user and prints result of their their:
# Sum
# Subtraction
# Multipication
# Division

num1 = int(input("Give me a number: "))
num2 = int(input("Give me another number: "))
sum = num1 + num2
sub = num1 - num2
mul = num1 * num2
divs = num1 / num2
print("Sum:", sum)
print("Substraction:", sub)
print("Multiplication:", mul)
print("Division:", divs)

# Declare a variable which is used to store bank account balance in euro (start balance of 2000 €). 
# Print current balance into the console. Ask from user how many euro will be added to the balance. 
# Then ask how many cents are added to the balance. 
# Print the balance after user requested changes are made.

balance = 2000
print("Current balance:", balance, "€")
euro_new = int(input("How many euros do you wish to add? "))
cent_new = int(input("How many cents do you wish to add? "))
cent = cent_new / 100
balance_new = float(balance + euro_new + cent)
print("Your new balance is:", balance_new)