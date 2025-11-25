# Check palindrome
'''st=input('enter a string:')
if st==st[::-1]:
    print('palindrome')
else:
    print('Not a palindrome')'''

'''def is_palindrome(s):
    cleaned=''.join(c.lower()for c in s if c.isalnum())
    return cleaned==cleaned[::-1]
print(is_palindrome("A man a plan a canal Panama"))'''

# Find the missing number
'''def missing_number(nums):
    n=len(nums)+1
    total=n*(n+1)//2
    return total-sum(nums)
print(missing_number([1,2,3,5]))'''

# Reverse a string
'''def reverse(s):
    return s[::-1]
print(reverse("hello"))'''


# Check for palindrome
'''def palindrome(s):
    return s==s[::-1]
print(palindrome("mom"))'''

# Find factorial
'''def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))'''

# Fabonacii series
'''def fabonacii(n):
    a,b=0,1
    for i in range(n):
        print(a,end=' ')
        a,b=b,a+b
fabonacii(5)'''

# Check prime number
'''def prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    else:
        return True
print(prime(7))'''

# Remove duplicates
'''def remove_duplicates(lst):
    return list(set(lst))
print(remove_duplicates([1,2,3,1,3,4,5]))'''

# Find the duplicates
'''def find_duplicates(lst):
    return list(set([x for x in lst if lst.count(x)>1]))
print(find_duplicates([1,2,3,4,1,2,4,5,6]))'''

#  Find the First Non-Repeating Character
'''from collections import Counter
def first_unique_char(s):
    count=Counter(s)
    for ch in s:
        if count[ch]==1:
            return ch
    return None
print(first_unique_char('aabbcde'))'''

'''from collections import Counter
data = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
count=Counter(data)
print(count)'''

# Flatten a Nested List
'''a=[[1,2],[3,4],[5,6]]
b=[]
for sub_list in a:
    b.extend(sub_list)
print(b)'''

'''a=[[1,3],2,[4,5],[6,7],8]
b=[]
for item in a:
    if isinstance(item,list):
        b.extend(item)
    else:
        b.append(item)
print(b)'''

'''def flatten(lst):
    result=[]
    for item in lst:
        if isinstance(item,list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
print(flatten([1,[2,[3,4],5],6]))'''


# largest element in a list
'''def largest(lst):
    return max(lst)
print(largest([1,2,7,9,4,53]))'''

# Sort a Dictionary by Value
'''def sort_dict(d):
    return dict(sorted(d.items(),key=lambda item:item[1]))
print(sort_dict({'a': 3, 'b': 1, 'c': 2}))'''

# Check if Two Strings Are Anagrams
'''s1=input('Enter a string :')
s2=input('Enter a string :')
if len(set(s1)^set(s2))==0:
    print('Anagram')
else:
    print('Not a anagram')'''


'''from collections import Counter
def anagram(s1,s2):
    return Counter(s1)==Counter(s2)
print(anagram("silent","listen"))'''


# Read a File and Count Words
'''def count_words(filename):
    with open(filename, 'r') as file:
        text = file.read()
        return len(text.split())# Save this as a .txt file and test with: count_words("sample.txt")'''

# Write to a file
'''def write_to_file(filename, content):
    with open(filename, 'w') as file:
        file.write(content)

write_to_file("output.txt", "Hello, Python!")'''



# Create a Simple Class with Methods
'''class Rectangle:
    def __init__(self,width,height):
        self.width=width
        self.height=height
    def area(self):
        return self.width*self.height
obj=Rectangle(5,3)
print(obj.area())'''


# Class Inheritance Example
'''class Animal:
    def sounds(self):
        return "normal sound"
class Dog(Animal):
    def sounds(self):
        return "Bow Bow"
D=Dog()
print(D.sounds())'''

# Simple Function Decorator
'''def decorator(func):
    def wrapper():
        print('Before calling a function')
        func()
        print('After calling a function')
    return wrapper
@decorator
def show():
    print('Hello')
show()'''

# Try-Except Block
'''try:
    x=int("abc")
except ValueError as e:
    print("Caught an error:",e)'''

# Yield Fibonacci Numbers
'''def fibonacci(n):
    a,b=0,1
    for i in range(n):
        yield a
        a,b=b,a+b
for num in fibonacci(5):
    print(num,end='')'''

# Custom Exception
'''class MyError(Exception):
    pass

def check_value(x):
    if x < 0:
        raise MyError("Negative value not allowed")

check_value(-1)  # Raises MyError'''

# Using threading
'''import threading
def print_numbers():
    for i in range(5):
        print(i)
t1 = threading.Thread(target=print_numbers)
t1.start()
t1.join()'''

# Using asyncio
'''import asyncio
async def greet():
    print("Hello")
    await asyncio.sleep(1)
    print("World")
asyncio.run(greet())'''


# Using map, filter, and reduce
'''from functools import reduce
nums = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, nums))       # [1, 4, 9, 16]
evens = list(filter(lambda x: x % 2 == 0, nums)) # [2, 4]
total = reduce(lambda x, y: x + y, nums)         # 10'''

# Basic Metaclass Example
'''class Meta(type):
    def __new__(cls, name, bases, dct):
        print(f"Creating class {name}")
        return super().__new__(cls, name, bases, dct)
class MyClass(metaclass=Meta):
    pass
'''


# Reverse a string without using slicing
'''def reverse(s):
    reversed=''
    for char in s:
        reversed=char+reversed
    return reversed
print(reverse('Hello'))'''

# Check if a number is prime
'''def prime(n):
    if n<0:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return  False
    else:
        return True
print(prime(7))'''

# Find the factorial of a number (loop or recursion)
'''num=int(input('Enter a number :'))
f=1
while num>1:
    f=f*num
    num=num-1
print(f)'''

'''def factorial(n):
    if n==1:
        return 1
    return n*(factorial(n-1))
print(factorial(5))'''


# Count the frequency of each character in a string
'''def frequency(s):
    freq={}
    for i in s:
        freq[s]=freq.get(s,0)+1
    return freq
string="Hello world"
print(frequency(string))'''

# Remove duplicates from a list without using set(

'''def duplicates(lst):
    result=[]
    for item in lst:
        found=False
        for unique in result:
            if item==unique:
                found=True
                break
        if not found:
            result.append(item)
    return result
print(duplicates([1,2,3,2,4,5,6,5,7,8]))'''

'''def remove(s):
    return list(set(s))
print(remove([1,2,3,2,4,5,6,5]))'''


# Check if a string is a palindrome
'''def palindrome(s):
    return s==s[::-1]
print(palindrome("madam"))'''


# Find the largest and second largest number in a list
'''x=[10,20,50,60,70]
first=float('-inf')
second=float('-inf')
for i in x:
    if i>first:
        second=first
        first=i
    if i>second and i<second:
        second=i
print('first=',first,'second=',second)'''

# Find minimum and maximum
'''def largest(numbers):
    largest=numbers[0]
    smallest=numbers[0]
    for num in numbers:
        if num<smallest:
            smallest=num
        if num>largest:
            largest=num
    return smallest,largest
values=[1,6,8,9765,43,24]
maximum,minimum=largest(values)
print('maximum:',maximum)
print('minimum:',minimum)'''

# Print Fibonacci series up to N terms
'''def febonacci(n):
    a,b=0,1
    for i in range(n):
        print(a,end='')
        a,b=b,a+b
febonacci(5)'''

# Find all even numbers from a given list
'''def numbers(n):
    return [num for num in n if num%2==0]
print(numbers([1,2,3,4,5,6,7,8,9,10]))'''

# Find sum of all even numbers    
'''x=[1,2,3,4,5,6,7,8]
s=0
for i in range(0,len(x)):
    if i%2==0:
        s=s+x[i]
print(s)'''

'''x=[1,2,3,4,5,6,7,8]
s=sum(x[::2])
print(s)'''


# Sum of elements in a nested list (like  → 10)
'''s=[1, [2,3], 4]
output=[]
for item in s:
    if isinstance(item,list):
        output.extend(item)
    else:
        output.append(item)
d=sum(output)
print(d)'''

# Find missing number in sequence (e.g. 1,2,3,5,6 → 4)
'''def find_missing_number(seq):
    full_range=range(min(seq),max(seq)+1)
    return sum(full_range)-sum(seq)
sequence=[1,2,3,5,6]
missing=find_missing_number(sequence)
print("Missing number:",missing)'''

# Count vowels and consonants in a string
'''def count(s):
    vowels='aeiouAEIOU'
    v_count=c_count=0
    for char in s:
        if char.isalpha():
            if char in vowels:
                v_count+=1
            else:
                c_count+=1
    return v_count,c_count
text="Hello world"
vowels,consonants=count(text)
print("vowels:",vowels)
print("consonants:",consonants)'''


# Swap two numbers without using a third variable
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("a:",a,"b:",b)'''


# Flatten a list of lists (like [[1,2], [3,4]]
'''a=[[1,2], [3,4]]
b=[]
for i in a:
    if isinstance(i,list):
        b.extend(i)
    else:
        b.append(i)
print(b)'''


# Find the first non-repeating character in a string
'''from collections import Counter
def non(s):
    count=Counter(s)
    for ch in s:
        if count[ch]==1:
            return ch
    return None
print(non('aabbcde'))'''
        

# Check if two strings are anagrams
'''s1=input('enter:')
s2=input('enter:')
if len(set(s1)^set(s2))==0:
    print('anagram')
else:
    print('Not a anagram')'''

# Find common elements between two lists
'''l1=[1,2,3,4]
l2=[3,4,5,6]
output=list(set(l1)&set(l2))
print(output)'''

# Implement your own map() / filter() using loops
# Map
'''def my_map(func, iterable):
    result = []
    for item in iterable:
        result.append(func(item))
    return result
nums = [1, 2, 3, 4]
squared = my_map(lambda x: x**2, nums)
print("Mapped (squared):", squared)

# Filter
def my_filter(func, iterable):
    result = []
    for item in iterable:
        if func(item):
            result.append(item)
    return result
nums = [1, 2, 3, 4, 5]
evens = my_filter(lambda x: x % 2 == 0, nums)
print("Filtered (evens):", evens)'''


# Group words that are anagrams (["eat", "tea", "ate"] → groups)











































































































































