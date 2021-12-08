# 9.2

import os

path = '/Users/Jaka/'

# Make a program to try to read all the files on the root of the hard disk C on a Windows machine. 
try:
    files = os.listdir(path)
    for f in files:
        print(f)
except:
    print("Failed to read file")

# View files on the console. Then try adding the file 'ayho.txt' to the root of C 
filename = "ayho.txt"
try:
    file = open("C:\\" + filename, "w")
    file.write("Add file to root")
    file.close()
# What happened? Repair the program so that it does not crash.
except:
    print("Failed to create file to drive root")
# I would need admin permission to make changes to root