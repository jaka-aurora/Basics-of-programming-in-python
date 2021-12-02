# 9.3
# calling the TypeError exception doesn't show the full error message


def isthiszero(num):    # function takes one parameter and returns true if value is zero
        if num == 0:
            return True
        elif isinstance(num, int) or isinstance(num, float) and num != 0: # checks if the parameter is a number is not a zero
            return False
        else:
            raise TypeError("Input must be a number") # raises exception if parameter is not a number

try:
    print(isthiszero(0.1))
except TypeError:
    print("Input must be number")
