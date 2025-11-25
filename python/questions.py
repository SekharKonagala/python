# 1.what we should learn in python as fresher

# 🔰 Beginner Level (Foundations)
These are the essentials to understand the language basics.

Python Syntax and Basics

Variables and Data Types (int, float, str, bool)

Comments and indentation

print() and input handling

Control Flow

if, elif, else

Comparison and logical operators

Loops

for and while loops

break, continue, and range()

Data Structures

Lists

Tuples

Dictionaries

Sets

Functions

Defining and calling functions

Arguments and return values

*args and **kwargs (optional)

String Manipulation

Basic operations (join, split, strip, etc.)

String formatting (f-strings, .format())

Basic Error Handling

Try-Except blocks

# 🧰 Intermediate Level
These help with real-world problem-solving.

File Handling

Reading/writing files with open()

Modules and Packages

Importing built-in and external libraries

pip and venv

Object-Oriented Programming (OOP)

Classes and objects

Constructors (__init__)

Inheritance and polymorphism

Basic Data Structures & Algorithms

Sorting, searching

Recursion

Time complexity (basic idea)

List Comprehensions and Lambda Functions

Compact ways to write loops

Functional programming with map(), filter(), reduce()

# 🧪 Practice
Small Projects

Calculator

To-do list

Number guessing game

Problem-Solving

Practice on platforms like HackerRank, LeetCode, or Codeforces

# 🚀 Advanced Topics (Optional for Freshers)
After mastering the basics, you can explore:

Web Development (Flask, Django)

Data Analysis (Pandas, NumPy, Matplotlib)

APIs (REST API with requests)

Automation (with os, shutil, smtplib, selenium)

Databases (SQLite, PostgreSQL with sqlite3, SQLAlchemy)


# 2.what we should learn in python functions as fresher
# ✅ 1. Defining a Function

def greet():
    print("Hello!")
    
'''Use def keyword.
Function name.
Parentheses (even if no parameters).
Colon : and proper indentation.'''

# ✅ 2. Calling a Function
greet()  # Output: Hello!
# ✅ 3. Function Parameters and Arguments

def greet(name):
    print("Hello", name)

greet("Alice")
'''Positional arguments

Multiple parameters'''

# ✅ 4. Return Statement

def add(a, b):
    return a + b

result = add(5, 3)
print(result)
'''Use return to send back a result.

Understand None is returned if there’s no return.'''

# ✅ 5. Default Parameter Values

def greet(name="Guest"):
    print("Hello", name)

greet()           # Output: Hello Guest
greet("Sekhar")   # Output: Hello Sekhar
# ✅ 6. Keyword Arguments

def student(name, age):
    print(f"Name: {name}, Age: {age}")

student(age=20, name="Ravi")
# Parameters can be passed by name.

# ✅ 7. Variable-Length Arguments
*args for multiple positional arguments

def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3))  # Output: 6

#2. **kwargs for multiple keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="John", age=25)
# ✅ 8. Scope of Variables
# Local vs Global Variables
x = 10  # global

def change():
    x = 5  # local
    print(x)

change()   # Output: 5
print(x)   # Output: 10
# ✅ 9. Docstrings (Documentation Strings)

def greet(name):
    """This function greets a person by name."""
    print("Hello", name)

print(greet.__doc__)
# Used to describe what the function does.

# ✅ 10. Lambda (Anonymous) Functions (optional at fresher level)

add = lambda a, b: a + b
print(add(3, 4))  # Output: 7
#One-line functions for simple operations.

# 🧪 Practice Ideas
Function to find the largest of three numbers.

Function to check if a number is even or odd.

Function to calculate factorial.

Function to reverse a string.


#3. what are commonly asked programs in python for freshers

# ✅ Basic Python Programs
1.Hello World Program

2.Swap two numbers (with and without a third variable)

3.Check if a number is even or odd

4.Check if a number is positive, negative, or zero

5.Find the largest/smallest among three numbers

# 🔢 Number-Based Programs
6.Check if a number is prime

7.Print prime numbers in a range

8.Find the factorial of a number

9.Check if a number is a palindrome

10.Check if a number is an Armstrong number

11.Check if a number is perfect

12.Generate Fibonacci sequence

13.Sum of digits of a number

14.Reverse a number

# 🔁 Loop and Pattern Programs
15.Print multiplication table

16.Print star patterns (triangle, pyramid, inverted pyramid)

17.Count the number of digits in a number

18.Find sum of n natural numbers

# 🔠 String Programs
19.Check if a string is palindrome

20.Reverse a string

21.Count vowels and consonants

22.Count words in a sentence

23.Remove duplicate characters from a string

24.Check if two strings are anagrams

# 📋 List and Array Programs
25.Find the largest/smallest element in a list

26.Find the second largest element

27.Remove duplicates from a list

28.Sort a list without using sort()

29.Reverse a list

30.Sum of elements in a list

# 📚 Function-Based Programs
31.Calculator using functions

32.Check prime using a function

33.Factorial using recursion

34.Fibonacci using recursion

📁 File Handling Basics
35.Read and write to a text file

36.Count words/lines in a file

# ⭐ Bonus (for slightly advanced practice)
37.Simple number guessing game

38.Basic contact book (dictionary-based)

39.Simple password generator

40.Basic student marks report using dictionary
