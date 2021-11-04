# Make a program that asks the user for the first and last name. 
# Print the first letter of the user's first name as many times as there are letters in the first name. 
# Then print the user's last name in reverse order.

ask1 = str(input("Your First Name: "))
ask2 = str(input("Your Last Name: "))
first = len(ask1)*ask1[0]
mirror = ask2[::-1]
print(first, mirror)

# Make a function lottery(), which draws the 7 random numbers of the lottery line in range 1-40. 
# Verify that one lottery line does not include same number multiple times. 
# Ask user how many lottery number sets to generate and print them to the console.

import random

def lottery():
    numbers = [0,0,0,0,0,0,0]
    position = 0
    
    while True:
        number = random.randrange(1,41)

        if number in numbers:
            continue

        numbers[position] = number
        position += 1
        if position >= 7:
            break

    return sorted(numbers)
 
num_sets = int(input("How many sets?"))
for i in range(0,num_sets):
    print(lottery())