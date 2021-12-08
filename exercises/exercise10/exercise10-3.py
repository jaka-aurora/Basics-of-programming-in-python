# 10.3 
# Make a program that asks the user for numbers (either an integer or a floating point number) 
# and save the integers in a different file than the floating point numbers.
# The application should be terminated if the user does not enter an integer or a floating point number.
# Use a text editor to check the contents of the files.


ask = input("Give me a number: ")
num_int = []
num_float = []

def switch_float(a):
    f = float(a)
    return f

while True:
    try:
        ask_to_num = switch_float(ask)
        if float.is_integer(ask_to_num):
            num_int.append(ask)
            ask = input("Give me a number: ")
        else:
            num_float.append(ask)
            ask = input("Give me a number: ")
    except ValueError:
        print("Input is not a number!")
        break
        
num_int_file = open("num_int.txt", "w")
num_int_file.write("\n".join(num_int))
num_int_file.close()

num_float_file = open("num_float.txt", "w")
num_float_file.write("\n".join(num_float))
num_float_file.close()

print("Your inputs have been saved in files.")
