# 7.2.
# declare a class Cat
class Cat():

    def __init__(self, name = "", color = ""): # initializes Cat-object name and color
        self.name = name
        self.color = color

    def __str__(self):
        return "Name: " + self.name + ", color: " + self.color

    def meow(self, name = ""): # method meow that makes cats meow
        return self.name + " says: Meoooooow!"

# new Cat objects
cat1 = Cat("Kit", "black")
cat2 = Cat("Kat", "white")

print(cat1)
print(cat2)

print(cat1.meow())
print(cat2.meow())