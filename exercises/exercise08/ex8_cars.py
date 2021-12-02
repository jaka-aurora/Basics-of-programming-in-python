# 8.3
# store data for 10 different cars

car = {
    "registration": "",
    "brand": ""
}

ask1 = input("New registration: ")
ask2 = input("New car make: ")

def cars():
    car.update({'registration' : ask1})
    car.update({'brand' : ask2})

    return car

# def cars():
    
#     for registration, brand in car.items():
#         car["registration"] = input("Input new car registration: ")
#         car["brand"] = input("Input new car brand: ")
#         if len(car.keys()) >= 3:
#             break
#     return car
   
print(cars())




