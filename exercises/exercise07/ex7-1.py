# 7.1.
# declare a class Human

class Human:

    def __init__(self, name = "", age = 0): # initializes Human-object name and age
        self.name = name
        self.age = age
        
    def __str__(self): # overrides Human class str function to print object information
        return "Name: " + self.name + ", Age: " + str(self.age)

# new Human objects
name1 = Human("Adam", 18) 
name2 = Human("Eva", 18)

print(name1)
print(name2)