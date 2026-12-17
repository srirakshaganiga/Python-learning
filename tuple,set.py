h=("23","gdf")
print(h)
print(h[0])
g=("hello","mam")
c=h+g
print(c)
"""Tuple Operations:

Create a tuple with 5 elements.
Try to modify one of the elements. What happens?
Perform slicing on the tuple to extract the second and third elements.
Concatenate the tuple with another tuple."""
s=("s","r","t","u","v")
print(s)
print(s[1:2])
r=("a","b")
t=s+r
print(t)

"""set Operations:

Create two sets: one with your favorite fruits and another with your friend’s favorite fruits.
Find the union, intersection, and difference between the two sets.
Add a new fruit to your set.
Remove a fruit from your set using both remove() and discard(). What happens when the fruit doesn’t exist?
:"""
b={1,3,5}
c={6,7,8}
print(b|c)
print(b&c)
b.add(9)
b.remove(3)
b.discard(5)
"""Tuple and Set Comparison
Create a list of elements and convert it into both a tuple and a set.
Print both the tuple and the set.
Try to add new elements to the tuple and set. What differences do you observe?"""
l=[1,3,5,6]
print(l)
c=tuple(l)
z=set(l)
print(c)
print(z)

