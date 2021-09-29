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

sets = int(input("How many lottery number sets to generate? "))
def lottery(draws):
    draws = sets
    pop = range(41)
    sample = random.sample(pop, k= 7)
    for value in range(draws):
        return sample

print(lottery(sets))


draws = int(input("How many lottery number sets to generate? "))
pop = range(41)
sample = random.choices(pop, k= 7)
while draws > 0:
    for value in range(draws):
        print(sample)
    if draws not in range(draws):
        break
