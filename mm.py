s=[
    {'n':'a','q':10},
     {'n':'j','q':30},
    {'n':'z','q':17}
]
s.sort(key=lambda x:x["q"],reverse=True)
print(s)