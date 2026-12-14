""" What is a List?
A list is a collection of items that are ordered, mutable (changeable), and allow duplicate elements. Lists can hold items of different data types, such as integers, strings, or even other lists."""

items = ["milk","su","bru"]
print(items[-1])
"""list is mutable n allow dublicate element"""
"""pop means remove the last element"""
items.pop()
print(items)
"""if first element to remove"""
items.pop(0)
print(items)
"""to add any new element"""
items.append("moms magic")
print(items)
"""to remove particular"""
items.remove("su")
print(items)
item=[10,20,30,40]
print(item)
"""if 100,200,300 there if we use append it will go anything to last we want particular position then use insert"""
item.insert(2,15)
print(item)

"""2. Accessing List Elements
You can access individual elements in a list using indexing. Remember that Python uses zero-based indexing, so the first item is at index 0.

Syntax:
list_name[index]"""
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # Output: apple
print(fruits[2])  # Output: cherry
print(fruits[-1])  # Output: cherry
print(fruits[-2])  # Output: banana
"""3. Modifying Lists
Lists are mutable, which means you can change the value of items in a list.

Changing a specific element:
Adding elements:
append(): Adds an element to the end of the list.
insert(): Inserts an element at a specific index.
Removing elements:
remove(): Removes the first occurrence of an element.
pop(): Removes the element at a specific index (or the last item if no index is provided).
clear(): Removes all elements from the list."""
""". Slicing Lists
You can extract a portion of a list using slicing.

Syntax:
list_name[start:stop:step]
start: The index to start the slice (inclusive).
stop: The index to stop the slice (exclusive).
step: The number of steps to skip elements (default is 1)."""
s=[1,2,3,5,6,7,90]
print(s[1::2])
print(s[0::2])
numbers = [0, 1, 2, 3, 4, 5, 6]
print(numbers[1:4])  # Output: [1, 2, 3] (from index 1 to 3)
print(numbers[:4])  # Output: [0, 1, 2, 3] (from start to index 3)
print(numbers[2:])  # Output: [2, 3, 4, 5, 6] (from index 2 to end)
print(numbers[::2])  # Output: [0, 2, 4, 6] (every 2nd element)
"""5. List Functions and Methods
Python provides several built-in functions and methods for working with lists.

5.1 Common Functions:
len(list): Returns the number of elements in the list.
sorted(list): Returns a new sorted list without changing the original list.
sum(list): Returns the sum of elements in a list (for numerical lists) Common Methods:
index(element): Returns the index of the first occurrence of the specified element.
count(element): Returns the number of occurrences of an element in the list.
reverse(): Reverses the elements of the list in place.
sort(): Sorts the list in place (ascending by default)
6. Nested Lists
Lists can contain other lists, allowing you to create nested lists. This can be useful for storing matrix-like data structures.
"""
m=[
    [10,20,30],
    [11,12,13],
    [8,6,3]
]
print(m)
print(m[0])
print(m[0][0])
"""List Manipulation Exercise:

Create a list of 5 items (strings or numbers).
Add a new item to the end of the list and another at the second position.
Remove the third item from the list.
Print the list after each operation.
"""
list1=["p","q","R","s","t"]
list1.append("u")
print(list1)
list1.insert(2,"qq")
print(list1)
list1.pop(3)
print(list1)
"""Reverse and Sort a List: Create a list of numbers and:

Sort it in descending order.
Reverse the sorted list and print it."""
l=[2,4,6,9,5]
l.sort(reverse=True)
print(l)
l.reverse()
print(l)