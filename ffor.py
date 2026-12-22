n="sriraksha"
for index,i in enumerate(n):
    print(i)

    #for with else
    s=[12,34,56,78,55]
    for i in s:
        print(i)
    else:
        print("all printed")

#use of for 
s=[1,2,4,5,6]
for i in s:
    print(i)
    if i==5:
        break
else:
    print("all printed")


    #convert into items using .item()

    #tuple 
for i in range(2,11):
    for j in range(1,11):
        print(i,"X",j,"=",i*j)
    print("----------------------")
    i=i+1

laddus = 5
friends = ["Rahul", "Sneha", "Aman", "Priya"]

for friend in friends:
    if laddus > 0:
        print(f"{friend} gets a laddu!")
        laddus -= 1
    else:
        print("No laddus left!")

for i in range(1,11):
    print("3 X",i,"=",3*i)

total = 0

for i in range(1, 11):
    total = total + i

print("Sum of numbers from 1 to 10 is:", total)

a=[1,2,3,4,5,6,7,8,9,10]
for  i in a:
    i=sum(a)
    print(i)
    break

a=input("enter a name")
v=["a","e","i","o","u","A","E","I","O","U"]
for i in a:
    if i in v:
        print(f" vowels {v} are present in {a}")
a = input("Enter a string: ")
count = 0

for i in a:
    if i in "aeiouAEIOU":
        count = count + 1

print("Total number of vowels:", count)    