#declare tuple of names and print
nametuple = ("Imam", "Velikih", "Mentalnih", "Poteskoca", "Frende")
print("Contents of nametuple is: ", nametuple)

print("Tuple element at index 1: ", nametuple[1])
print("Tuple element at index -1: ", nametuple[-1])
print("Tuple element at index 2:5: ", nametuple[2:5])

#tuple can't be modified in any way
#nametuple[0] = "Roger"
#print("Contents of nametuple is: ", nametuple)

#tuple can be converted to list
namelist = list(nametuple)
namelist[1] = "Ogromnih"
nametuple = tuple(namelist)
print("Contents of nametuple is: ", nametuple)

#tuple with only item must be declared with trailing comma, otherwise it will be seen as a string
nametuple = ("Joe",)
print(type(nametuple))