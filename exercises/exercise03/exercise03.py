# Make a program that asks the user his/her age.
# if the age is less than 13 years, print "child"
# if the age is 13-19 years, print "teen"
# if it is 20-65 years old, print "adult"
# otherwise print "senior".

user_age = int(input("How old are you? "))
if user_age < 13:
    print("Child")
elif user_age >= 13 and user_age < 19:
    print("Teen")
elif  user_age >= 20 and user_age <= 65:
    print ("Adult")
else:
    print("Senior")


# Make a program that asks the user for 3 integers and prints the largest of them.

big1 = int(input("Give me a number: "))
big2 = int(input("Give me another number: "))
big3 = int(input("One more, please: "))
for i in range(big1, big2, big3):
    print("Max value:", max(big1, big2, big3))

# Make a program that gives the student a grade according to the table below.
# Ask for a points on the console and print the grade

points = int(input("Insert your points: "))
if points == 0 or points == 1:
    print("Grade: 0")
elif points == 2 or points == 3:
    print("Grade: 1")
elif points == 4 or points == 5:
    print("Grade: 2")
elif points == 6 or points == 7:
    print("Grade: 3")
elif points == 8 or points == 9:
    print("Grade: 4")
elif points >= 10:
    print("Grade: 5")
else:
    print("Please, insert your points to receive a grade!")