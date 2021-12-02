import os

path = '/Users/Jaka/'

try:
    files = os.listdir(path)
    for f in files:
        print(f)
except:
    print("Failed to read file")

filename = "ayho.txt"
try:
    file = open("C:\\" + filename, "w")
    file.write("Add file to root")
    file.close()
except:
    print("Failed to create file to drive root")

# I would need admin permission to make changes to root