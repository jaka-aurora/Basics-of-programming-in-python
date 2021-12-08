# 8.3
# store data for 10 different cars

# Implement a program that can store data for ten different cars. 
# Car should have at least registration number (eg ABC-123) and car make (eg Skoda). 
# Invent various registration numbers and car brands by yourself. 
# Save the data of ten cars to the collection of your choice. 

import random

def car():
    registration = ["ABC-123", "ABC-456", "FGD-678", "JKL-987", "OPL-908", "POL-438", "WQL-298", "ALS-186", "DUJ-520", "UZS-157"]
    brand = ["Audi", "BMW", "Ford", "Opel", "Skoda", "Volvo", "VW", "Hyundai", "Kia", "Citroen"]
    all_c = []
    i = 0
    while i < len(registration):
        c = (registration[i],random.choice(brand))
        i = i + 1
            
        all_c.append(c)
        if len(all_c) < 10:
            continue
        elif len(all_c) >= 10:
            break
    return all_c
print(car())
print(sorted(car())) # and then in alphabetical order by registration number.
