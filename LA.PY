#ONE LLINE FUNCTION FOR ANANMOUS FUNCTION:
add=lambda a,b:a+b
print(add(5, 3))
d=lambda a:2*a
print(d(9))
s=[
    {'n':'a','q':10},
     {'n':'j','q':30},
    {'n':'z','q':17}
]
s.sort(key=lambda x:x["q"])
print(s)