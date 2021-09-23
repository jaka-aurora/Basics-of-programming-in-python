import datetime

number_a = 123
number_A = 456

# this line is a comment

"""
This is a long block of comments

over multiple lines

"""

def my_function(x):
    """ purpose of the function is to increase given prameter by one 
    
    Parameters
    ----------
    x: int
        a numeric value that will be increased by one
    
    Returns
    -------
    int
        increase parameter 'x' by one and returns result from the function
    """

    return x + 1

# print current date and time
print(datetime.datetime.now())

# declare variable 'name' and assign some text into it
name = "Jaka Cosic"

# print contents of variable 'name'
print(name)

# call the function
value = my_function(100)
print(value)