number = 10
while number >= 0 and number < 100:     #we can write same conditionals as for if statements
    print(number)
    number -= 1

for i in range(10):
    print("Looping range(10): ", i)

for i in range(5, 10):
    print("Looping range(5, 10): ", i)
    
for i in range(0, 10, 2):   #treci broj govori za koliko se brojevi povecavaju, dakle za 2
    print("Looping range(0, 10, 2): ", i)

for character in "Basics of programming with Python":
    print(character)

text = "Basics of programming with Python"
for character in text:
    print(character)

names = ["Jani", "John", "Cherry", "Jack"]
for name in names:
    for character in name:
        print(character)

names = ["Jani", "John", "Cherry", "Jack"]
for name in names:
        print(name)

# use of break and continue
print("Running a while look with break and continue")
number = 0
while True:
    number = int(input("Enter a number (0 to exit, 100 ignored)"))
    if number == 0:
        break
    elif number == 100:
        print("Ignored")
        continue

    print ("You entered: ", number)
print("All done, exiting app")