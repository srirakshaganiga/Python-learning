"""input output1.1 Input from the User:
In Python, we use the input() function to take input from the user. 
The data entered by the user is always received as a string, so if you want to use it as a different data type (e.g., integer or float), you'll need to convert it using type conversion functions like int() or float()."""

name = input("Enter your name: ")
age = int(input("Enter your age: "))  # Convert input to integer

""".2 Output to the Console:
The print() function is used to display output to the console. You can use it to display text, variables, or results of expressions.

print("Hello, " + name + "! You are " + str(age) + " years old.")
You can also use f-strings (formatted string literals) for more readable code:

print(f"Hello, {name}! You are {age} years old.")
2. String Manipulation
Strings are sequences of characters. Python provides many useful methods to manipulate strings.

2.1 Common String Operations:
Concatenation: Joining two or more strings together using the + operator.

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Output: "John Doe"
Repetition: Repeating a string multiple times using the * operator.

greeting = "Hello! " * 3
print(greeting)  # Output: "Hello! Hello! Hello! "
2.2 String Methods:
upper(): Converts a string to uppercase.
lower(): Converts a string to lowercase.
strip(): Removes leading and trailing spaces from a string.
replace(old, new): Replaces a substring with another string.
message = "  Hello, World!  "
print(message.strip())  # Output: "Hello, World!"
print(message.upper())  # Output: "HELLO, WORLD!"
print(message.replace("World", "Python"))  # Output: "Hello, Python!"
2.3 Accessing String Characters:
You can access individual characters in a string using indexing. Python uses zero-based indexing, so the first character has an index of 0.

text = "Python"
print(text[0])  # Output: P
print(text[2])  # Output: t
You can also use negative indexing to start counting from the end of the string.

print(text[-1])  # Output: n
print(text[-3])  # Output: h
2.4 Slicing Strings:
You can extract a portion (substring) of a string using slicing.

text = "Python Programming"
print(text[0:6])  # Output: Python (extracts from index 0 to 5)
print(text[:6])  # Output: Python (same as above)
print(text[7:])  # Output: Programming (from index 7 to the end)
3. Comments in Python
Comments are ignored by the Python interpreter and are used to explain the code or leave notes for yourself or others. They do not affect the execution of the program.

Single-line comments start with #:

# This is a single-line comment
print("Hello, World!")
Multi-line comments can be written using triple quotes  These are often used to write detailed explanations or temporarily block sections of code:
"""

