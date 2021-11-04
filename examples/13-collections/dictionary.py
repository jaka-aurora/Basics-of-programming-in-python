bookdict = {
    1343432: "Book1",
    4324324: "Book2",
    5454354: "Book3",
    5432233: "Book4",
    7567575: "Book5",
}

print("Contents of the bookdict is: ", bookdict)

#access dictionary items with brackets and key (or 'get' function)
bookname = bookdict[4324324]
#bookname = bookdict.get(4324324)
print("Book is:", bookname)

#print all the keys in dictionary
for isbn in bookdict:
    print(isbn)

#print all the values in dictionary
for bookname in bookdict.values():
    print(bookname)

#print keys and values in the dictionart
for isbn, bookname in bookdict.items():
    print(isbn, bookname)

#check if specific key is found from dictionary
if 4324324 in bookdict:
    print("4324324 found in bookdict")

#add item to dictionary
bookdict[3442324] = "NewBook"
print("Contents of the bookdict after adding new item is:", bookdict)

#remove with pop
removedbook = bookdict.pop(4324324)
print("Contents of the bookdict after pop is:", bookdict)
print(removedbook)