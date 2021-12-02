#import the vehicle class from another source file
from vehicle import Vehicle

#declare an object  'datsun'  from 'Vehicle' class
datsun = Vehicle("Datsun", "100A", 998, 12)

#declare an object 'datsun' from 'Vehicle' class
# datsun = Vehicle()
# datsun.make = "Datsun"
# datsun.model = "100A"
# datsun.engine_cc =998
# datsun.power_kw = 12

#declare another object
toyota = Vehicle("Toyota", "Celica", 1588, 43)

# print cars
print(datsun)
print(toyota)

#use vehicle.horsepower function to get power as hp
print("datsun power is:", datsun.horsepower(), "hp")
print("toyota power is:", toyota.horsepower(), "hp")
