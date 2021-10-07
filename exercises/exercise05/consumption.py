from utils import calc_consumption

f = float(input("Enter fuel consumption, liter/100km: "))
c = float(input("Enter fuel price per liter: "))
d = float(input("Enter trip length in km: "))

print(calc_consumption(f,c,d))

