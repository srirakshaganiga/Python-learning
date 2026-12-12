"""1. Variables in Python
Variables in Python are used to store data values. They are created when you assign a value to them, and you don’t need to declare their type (Python is dynamically typed)."""
a=10
b=20#assigning variable
print(a,b)
name="raksha"
#if we want to print a then string passing#
print("a")
print(name)
"""Variable Naming Rules:
Variable names can contain letters (a-z, A-Z), numbers (0-9), and underscores (_).
Variable names must start with a letter or an underscore.
Variable names are case-sensitive (Name and name are different)."""
""""2. Data Types in Python
Python has various built-in data types. Some common ones are:

int: For integers (e.g., 1, -3, 100)
float: For floating-point numbers (e.g., 3.14, -0.001)
str: For strings (e.g., "Hello", "Python")
bool: For boolean values (True or False)"""
#Type Checking:
#You can use the type() function to check the type of a variable.         
print(type(a))                                                                                                                                                                                                                          
""""Type Conversion
Python allows you to convert between data types using functions like int(), float(), str(), etc."""
x=10.4
y=int(x)
print(x)
x=int(x)
print(x)
"""4. Arithmetic Operators
Python supports basic arithmetic operations like addition, subtraction, multiplication, division, and more.

Common Operators:
+ (Addition)
- (Subtraction)
* (Multiplication)
/ (Division)
// (Floor Division)
% (Modulus)
** (Exponentiation)
Examples:
a = 10
b = 3
print(a + b)  # Output: 13
print(a - b)  # Output: 7
print(a * b)  # Output: 30
print(a / b)  # Output: 3.3333...
print(a // b)  # Output: 3 (Floor Division)
print(a % b)  # Output: 1 (Modulus)
print(a ** b)  # Output: 1000 (Exponentiation)
"""
a=10
b=20
print(a*b)
print(a+b)
print(a**b)
print(a/b)
print(a%b)
print(a//b)
"""Swap Two Variables: Write a Python program that swaps the values of two variables with and without using a third variable."""
a=10
b=20
print("before swapping")
print(a,b)
a,b=b,a
print(f"after swapping a and b is{a,b}")