# 6.2.
# Create functions: celToFah ja fahToCel
# Functions take a temperature degree as parameter and convert it to between Fahrenheit and Celsius. 
# The converted temperature value is returned to one decimal place.
# Test each function by calling it with the numbers provided by the user.
# For example: print(celToFah(10.0)) returns value 50.0

# cel = float(input("Enter temperature in Celsius: "))
# fah = float(input("Enter temperature in Fahrenheit: "))

def celToFah(cel):
    fah = float((cel * (9/5)) + 32)
    return round(fah,1)

def fahToCel(fah):
    cel = float((fah - 32) * (5/9))
    return round(cel,1)

print(celToFah(10.7))
print(fahToCel(45.3))