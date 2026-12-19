i=1
while i<=10:
    print(i)
    i+=1
    """pin"""
pin = ""
correct_pin = "1234"
while pin != correct_pin:
    pin = input("Enter your PIN: ")
    if pin != correct_pin:
        print("Incorrect PIN. Try again.")
print("PIN accepted. You can proceed.")
available_seats = 5

while available_seats > 0:
    print(f"{available_seats} seats available.")
    booking = input("Do you want to book a seat? (yes/no): ").lower()
    
    if booking == "yes":
        available_seats -= 1
        print("Seat booked!")
    else:
        print("No booking made.")

print("All seats are booked!")
i=1
while i<=10:
    print(i)
    i+=1
 
i=1
while i<=20:
 if i%2==0:
     print(i)
i+=1




bt=8
while bt>0:
    a=input("yes/no").lower()
    if a==yes:
        bt-=1
        print(f"{bt} is there")
    else:
        print(f"{bt} left")
print("no left")

i=1
while i<=10:
    print(f"Happy new year{i}")
    i+=1
