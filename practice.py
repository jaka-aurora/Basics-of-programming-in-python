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
