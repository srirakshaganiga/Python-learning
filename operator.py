""""1. Assignment Operators
Assignment operators are used to assign values to variables. The simplest one is = which assigns the value on the right to the variable on the left. There are also compound assignment operators that combine arithmetic operations with assignment.

Common Assignment Operators:
=: Assigns value on the right to the variable on the left.
+=: Adds right operand to the left operand and assigns the result to the left operand.
-=: Subtracts the right operand from the left operand and assigns the result to the left operand.
*=: Multiplies the left operand by the right operand and assigns the result to the left operand.
/=: Divides the left operand by the right operand and assigns the result to the left operand.
%=: Takes modulus of left operand by right operand and assigns the result to the left operand."""
y=None
print(type(y))

x = 5  # Assigns 5 to x
x += 3 
print(x)
s=3
s+=2
print(s)
s=+2
print(s)
x -= 2  # Equivalent to x = x - 2, now x is 6
x *= 4  # Equivalent to x = x * 4, now x is 24
x /= 6  # Equivalent to x = x / 6, now x is 4.0
"""2. Comparison Operators
Comparison operators are used to compare two values. They return either True or False depending on the condition."""
a = 10
b = 20

print(a == b)  # Output: False
print(a != b)  # Output: True
print(a > b)  # Output: False
print(a < b)  # Output: True
print(a >= 10)  # Output: True
print(b <= 25)  # Output: True
""""Logical Operators
Logical operators are used to combine conditional statements. They evaluate expressions and return either True or False."""
x = 5
y = 10
z = 15

# and operator
print(x > 0 and y > 5)  # Output: True (both conditions are True)

# or operator
print(x > 10 or z > 10)  # Output: True (one of the conditions is True)

# not operator
print(not(x > 10))  # Output: True (reverses False to True)
"""Logical Operator Practice: Write a Python program that takes two numbers as input from the user and checks if:

Both numbers are greater than 10 (using and).
At least one of the numbers is less than 5 (using or).
The first number is not greater than the second (using not)."""
a=int(input("enter a number:"))
b=int(input("enter another number:"))
print(x>10 and y>10)
print(x<5 or y<5)
print(not(x>y))
"""Comparison Operator Challenge: Create a Python program that asks the user for their age and prints:

"You are an adult" if the age is greater than or equal to 18.
"You are a minor" if the age is less than 18.
Use >= and < comparison operators."""
a=int(input("enter age"))
print(a>=18,"eligible")
print(a<18,"not eligible")
"""Membership Operator Exercise: Write a Python program that:

Takes a string as input from the user.
Checks if the letter 'a' is in the string (using in).
Checks if the string doesn't contain the word "Python" (using not in)."""
str=input("enter a string")
print("a" in str)
print("python" not in str)
"""Bitwise Operator Task: Given two integers, write a Python program that:

Prints the result of a & b, a | b, and a ^ b.
Shifts the bits of a two positions to the left (a << 2).
Shifts the bits of b one position to the right (b >> 1)."""
a=5
b=3
print(a<<2)
print(b<<1)