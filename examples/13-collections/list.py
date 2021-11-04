#declare a list of numbers and intialize
list = [5,10,15]
a = 33

#append adds new item to the end of the list
list.append(100)
list.append(a)

#insert new item somewhere in the list
list.insert(1,7)
list.insert(0,9)
list.insert(-1,3)

#list items can be accessed by [] operator aka indexing
print("List element at index 1: ", list[1])
print("List element at index -2: ", list[-2])

#modified an item with index 1 to 60
list[1] = 60

#index can also be specified as range
print("List elements at range 4:7", list[4:7])

#it takes an actual value from the list. if the value is not in the list, there is an error
list.remove(10)
print("List contents after 10 was removed: ", list)

#pop allows  to remove an item by index and returns the value at that index
list.pop(1)
print("List contents after pop(1): ", list)
value = list.pop(1)
print("Pop value: ", value)

#another way to remove item by index is 'del'
del list[1]
print("List contents after del list[1]: ", list)

#clear removes all items from list
list.clear()

#print contents of the list
print("List contents: ", list)

#declare list of names and print
namelist = ["Ja", "Imam", "Mentalnih", "Problema"]
print(namelist)

#loop through the list
for name in namelist:
    print(name)

#use 'len' function to get number of elements in the collection
print("namelist length is: ", len(namelist))

if "Ja" in namelist:
    print("Yes, it is in the list")

#list can have different data types
testlist = [123, "123", 123.0]
print(testlist)

#naming a new list equal to an existing list does not make a copy. So changes to the new list changes the existing one.
anothernamelist = namelist
anothernamelist[0] = "Frende"
print(namelist)

anothernamelist = namelist.copy()
anothernamelist[0] = "Nemrem vise"
anothernamelist[-1] = "poteskoca"
print("Contents of namelist: ", namelist)
print("Contents of anothernamelist: ", anothernamelist)

#combine lists to a new list
combinedlist = namelist + anothernamelist
#combinedlist = namelist.copy()
#combinedlist.extend(anothernamelist)
print("contents of combinedlist: ", combinedlist)
