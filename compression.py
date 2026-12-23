sn={
    "A":10,
    "B":90,
    "c":103
}
for si in sn.values():
    print(si)
for si in sn.keys():
    print(si)
for s,i in sn.items():
    print(f"{s} ----{i}")
for st in si.items():
    print(si)
s=["a", "b", "c"]
r=[2,5,7]
si={}
for index,st in enumerate(s):
    si[st] = r[index]
print(si)

l=[0,3,5,63,6,2,5,3]
dl=[n*3 for n in l]
print(dl)

s="hjirjhhbfhrbh hdnvnjfvnjsn"
print(s.split("j"))

i=input("enter list").split()
l=[int(x) for x in i]
print(l)


l=[int(x) for x in input("enter list").split()]

print(l)
