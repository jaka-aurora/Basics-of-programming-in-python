number = int(input("Gimme a number: "))
if number == 10:
    print("number is 10")
elif number < 10:
    print("number is less than 10")
elif number >= 20:
    print("number is greater than or equal to 20")
else:
    print("number is in between 11 and 19")

# double equal indicates that somethis IS something else 
if number == 10: print("number is 10")
if number != 10: print("number is not 10")
if not number == 10: print("number is not 10")

number = 123
if number: print("not 10")

number = int(input("Gimme another number "))
# short-circuit operator, if the input doesn't meet the first condition, the operation fails in entirety
if number > 0 and number < 10: #need to write the entire phrase for the condition to make a valid condition
    print("number is between 0 and 9")
    # for if statements something needs to reslt from it
elif number >= 10 or number == 0:
    print("number is 10 or greater or number is 0")

number1 = 4
number2 = 43
if number1 < number2:
    pass        # for if statements something needs to reslt from it, with pass we can avoid that
#    print("Hello")

