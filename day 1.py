#Tokens are the smallest units of a Python program.

#Python has five types of tokens:

#Keywords – Reserved words in Python (e.g., if, else, while, for, def).
#Identifiers – Names given to variables, functions, and classes.
#Literals – Constant values assigned to variables (e.g., 10, "Hello", 3.14).
#Operators – Symbols that perform operations (e.g., +, -, *, /).
#Punctuators – Symbols like (), {}, [], ,, :,. used for syntax structuring.

#Sample Program


print('hello world')

''' This is a multi-line comment.
It spans multiple lines.'''

print("Hello, World!")
# This program calculates the area of a rectangle
length = 10
width = 5
area = length * width
if area > 30:
  print("Large area")
else:
  print("Small area")

#We Cannot start with a number.
#We can start with uppercase / lowercase letter (A-Z, a-z) but not special characters (@,$,#,....)
#No Space between letters, where as we can also use underscore as an identifier (_)
#Python is a Case-Sensitive language.


