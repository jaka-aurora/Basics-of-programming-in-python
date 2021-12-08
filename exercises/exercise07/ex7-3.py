# 7.3
# declare a class Car
class Car:

    def __init__(self, brand = "", model = "", price = 0):
        self.brand = brand
        self.model = model
        self.price = price
    
    def __str__(self):
        return self.brand + " " + self.model + " " + str(self.price)

# Create three Car objects
car1 = Car("Skoda", "Octavia", 3000)
car2 = Car("Audi", "A4", 4000)
car3 = Car("Volvo", "V70", 5000)

# calculate the combined price
total_sum = car1.price + car2.price + car3.price

print("car1:", car1)
print("car2:", car2)
print("car3:", car3)
print("Total price of the cars is", total_sum)


import random

def cars():
    random_car = Car()
    brands = ["Audi", "BMW", "Ford", "Opel", "Skoda", "Volvo", "VW"]
    list_cars = []

    while True:
        for i in brands:
            random_car.brand = random.choice(brands) # pick random brand from list of brands
            random_car.model = "unknown"
            random_car.price = random.randint(1000, 10000) # pick random price from range
        c = (random_car.brand, random_car.model, random_car.price)
        list_cars.append(c)
        if len(list_cars) < 5:
            continue
        if len(list_cars) > 5:
            break
        return list_cars
print(cars())