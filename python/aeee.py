# Print all elements of a tuple
'''t=(10,20,30,40)
for i in t:
    print(i)'''
# Sum of elements
'''num=[1,2,3,4,5]
total=0
for value in num:
   total+=value
print('sum of elements:',total)'''

# String to list
'''a='vcube'
output=[a[:i].lower() for i in range(1,len(a)+1)]
print(output)'''

# Sum of three elements
'''a=input('Enter a numbers:')
b=int(a[0])
c=int(a[1])
d=int(a[2])
e=b+c+d
print(e)'''

# Find the largest element in a tuple
'''t = (12, 45, 23, 67, 34)
largest=t[0]
for i in t:
    if i>largest:
        largest=i
print("largest :",largest)'''

# Find the smallest element
'''t = (12, 4, 19, 33)
small=t[0]
for i in t:
    if i<small:
        small=i
print("Small :",small)'''

# Count occurrences of element
'''t = (1, 2, 2, 3, 2, 4)
x=2
cnt=0
for i in t:
    if i==x:
        cnt+=1
print("count :",cnt)
# Count frequency of element'''

'''def add(s):
    freq={}
    for i in s:
        freq[i]=freq.get(i,0)+1
    return freq
s=[1,2,2,3,2,4]
res=add(s)
print(res)'''


# maximum and minimum
'''def big(numbers):
    largest=numbers[0]
    smallest=numbers[0]
    for num in numbers:
        if num>largest:
            largest=num
        if num<smallest:
            smallest=num
    return largest,smallest
values=[12, 45, 23, 67, 34]
maximum,minimum=big(values)
print("maximum:",maximum)
print("minimum:",minimum)'''


# Sum of elements in tuple
'''t = (5, 10, 15, 20)
total=0
for i in t:
    total+=i
print("Sum:",total)'''

# Sum of digits
'''def sum(r):
    s=0
    for i in str(r):
        s=s+int(i)
    return s
res=sum(145644)
print(res)'''


# Print tuple in reverse order
'''t=(10,20,30,40)
for i in range(len(t)-1,-1,-1):
    print(t[i])'''

# Find index of an element
'''t = (10, 20, 30, 20)
x=20
for i in range(len(t)):
    if t[i]==20:
        print("index:",i)
        break'''
# Convert List of Strings to Uppercase
'''names = ["sekhar", "raj", "kiran"]
upper_names = [name.upper() for name in names]
print(upper_names)'''


# Nested List Comprehension
'''matrix = [[1,2,3],[4,5,6]]
flatten = [num for row in matrix for num in row]
print(flatten)'''

# Convert List to Set (Remove Duplicates)
'''nums = [1,2,2,3,3,4,5,5]
unique = {n for n in nums}
print(unique)'''

# Shuffle a Matrix (2D list)
'''import random

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

random.shuffle(matrix)
print(matrix)'''

# Find index of an element
'''t = (10, 20, 30, 20) # [10,20,30,20]
x=20
for i in range(len(t)):
    if t[i]==x:
        print(i)
        break'''

# Reverse each word in a sentence
'''sentence = "python is easy"
rev = [word[::-1] for word in sentence.split()]
print(rev)'''


# Extract digits from a string
'''text = "a1b2c3d4"
digits = [int(ch) for ch in text if ch.isdigit()]
print(digits)'''


##t = (10, 20, 30, 40)
##d=list(t)
##output=[]
##for i in d:
##    output=[i]+output
##print(tuple(output))


##students = {
##    "101": {"name": "Sekhar", "age": 22},
##    "102": {"name": "Raj", "age": 23}
##}
##
##print(students["101"]["name"])


##names = ["sekhar", "raj", "kiran"]
##upper_names = [name.upper() for name in names]
##print(upper_names)

##matrix = [[1,3], 2, [4,5], [6,7], 8]
##flatten = [num for row in matrix for num in (row if isinstance(row, list) else [row])]
##print(flatten)


##text = "hello"
##vowels = "aeiou"
##result = ['*' if ch in vowels else ch for ch in text]
##print(result)


##text = "hello world"
##vowels = {ch for ch in text if ch in "aeiou"}
##print(vowels)


##nums=[1,2,2,3,3,4,5,5]
##output=set(nums)
##print(output)




# Bubble sort
'''x=[5,2,9,1,7]
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
print(x)'''


# Selection sort
'''x=[5,2,9,1,7]
for j in range(0,len(x)-1):
    min=j
    for i in range(j+1,len(x)):
        if x[i]<x[min]:
            min=i
    x[j],x[min]=x[min],x[j]
print(x)'''


# 
'''ascii_values = [65, 66, 67]
res=[chr(ch)for ch in ascii_values]
print(res)'''


# String repetation
'''username="sekhar"
print("* "*10+username+" *"*10)'''

# String concatination
'''username="sekhar"+" "+"chanti"
print(username)'''

# 
'''a=input()
a_len=len(a)
first_char=a[0]
no_of_stars=a_len-1
res=first_char+("*"*no_of_stars)
print(res)'''

# Square of numbers
'''n=1
while n<=10:
    print(n*n)
    n=n+1'''

# 
'''a = input("Enter a string: ")
if a:
    b = len(a)-1 
    d = a[0]
    c = "*" * b
    print(d + c)
else:
    print("No input provided.")'''

# 
'''n=5
for i in range(1,n+1):
    for j in range(65,65+i):
        print(chr(j),end=' ')
    print()'''
    
# Square number
'''num = int(input('Enter a number: '))
d = 1  
while d <= 100:
    if num % d == 2:
        print(f'squares of {d} is {d**2}')
    d += 1'''


# Sort elements of 2 lists
'''list1=[2,5,7,9]
list2=[2,5,7,9]
unique_list1 = sorted(list(set(list1)))
unique_list2 = sorted(list(set(list2)))

if unique_list1 == unique_list2:
    print("The sorted unique elements of both lists are the same.")
else:
    print("The sorted unique elements of both lists are different.")'''

# Selection Sort
'''x=[10,5,15,16,2,3,2,3,2]
for i in range(len(x)):
    min_value=min(x[i:])
    idx=x[i:].index(min_value)+i
    x[i],x[idx]=x[idx],x[i]
print(x)'''


# Longest word in a sentence
'''s="python is a programming language"
words=s.split()
res=''
for word in words:
    if len(word)>len(res):
        res=word
print(res)'''

# Remove duplicates
'''def duplicates(s):
    res=''
    seen=set()
    for char in s:
        if char not in seen:
            seen.add(char)
            res+=char
    return res
s="programming"
print(duplicates(s))'''

# Count words
'''s = "React and Tailwind make layout fun"
words=s.split()
res=len(words)
print(res)'''

# Compare two strings without using ==
'''s1='hello'
s2='hello'
if s1!=s2:
    print('Not equal')
else:
    for i in range(len(s1)):
        if s1[i]!=s2[i]:
            print(' Not Equal')
            break

    else:
        print('Equal')'''

# Max of two numbers
'''max=lambda a,b:a if a>b else b
print(max(10,20))'''

# Larger string by length
'''larger=lambda s1,s2:s1 if len(s1)>len(s2) else s2
print(larger("sekhar","chan"))'''

# Multiply 3 numbers
'''mul=lambda a,b,c:a*b*c
print(mul(10,20,30))'''

# Decorator for Function with Arguments
'''def dec(func):
    def inner(a,b):
        print('received',a,b)
        return func(a,b)
    return inner
@dec
def add(x,y):
    return x+y
print(add(10,20))'''

# Decorator for Functions with Any Number of Arguments
'''def num(func):
    def inner(*args,**kwargs):
        print('Arguments',args,kwargs)
        return func(*args,**kwargs)
    return inner
@num
def display(a,b,c=0):
    print(a+b+c)
num(display(10,20,c=30))'''

# Decorator that returns value
'''def smart_divide(func):
    def wrapper(a,b):
        if b==0:
            return "Cannot divide by zero"
        return func(a,b)
    return wrapper
@smart_divide
def divide(a,b):
    return a/b
print(divide(10,0))'''


# Measuring Execution Time (Performance Decorator)
'''import time
def timer(func):
    def inner():
        start=time.time()
        func()
        end=time.time()
        print("Time taken:",end-start)
    return inner
@timer
def info():
    for i in range(1,1000001):
        pass
info()'''

# closure
'''def outer():
    x=10
    def inner():
        print(x)
    return inner
fun=outer()
fun()'''

# Closure with Arguments
'''def outer(name):
    def inner():
        print("Hello",name)
    return inner
res=outer("sekhar")
res()'''

# Closure for Creating a Multiplier Function
'''def outer(x):
    def inner(n):
        return x*n
    return inner
double=outer(2)
triple=outer(3)
print(double(10))
print(triple(10))'''


# Generator Expression (Shortcut)
'''gen = (x*x for x in range(5))
print(next(gen))
print(list(gen))'''


# Using Generators for Large Data
'''def read_file(filename):
    with open(filename)as file:
        for line in file:
            yield line
for line in read_file("data.txt"):
    print(line)'''


# cProfile (Standard Library)
'''import cProfile

def test():
    for i in range(100000):
        pass

cProfile.run('test()')'''

# Change lowercase to uppercase
'''s="WE ARE GOOD STUDENTS"
res=''
for char in s:
    if char<='Z' and char>='A':
        res=res+chr(ord(char)+32)
    else:
        res=res+char
print(res)'''
    






































