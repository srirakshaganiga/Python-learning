def al(*a):
    print(f"helllo {a}")
al(1,3,5,5,6,7,7,7)
def n(*nu):
    return sum(nu)
a=n(5,5,6,53,3)
print(a)

def s(**a):
    for k,v in a.items():
        print(f"{k}:{v}")
s(n="h",j=2,t=90)
