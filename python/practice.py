# Add two numbers without use plus
'''def add_with_plus(a,b):
    while b!=0:
        carry=a&b
        a=a^b
        b=carry<<1
    return a
num1=15
num2=27
result=add_with_plus(num1,num2)
print(f"Sum of {num1} and {num2} is {result}")
'''

# Factorial of a number
'''num=int(input('Enter a number:'))
f=1
while num>1:
    f=f*num
    num=num-1
print(f)'''

# Prime number
'''num=int(input('Enter a number:'))
cnt=0
d=1
while d<=num:
    if num%d==0:
        cnt=cnt+1
    d=d+1
if cnt==2:
    print('Prime')
else:
    print('Not prime')
'''

# Generate febonacii series
'''num=int(input('Enter a number :'))
a,b=0,1
print(a,b,end=' ')
i=1
while i<num-2:
    c=a+b
    print(c,end=' ')
    a=b
    b=c
    i=i+1'''


# Simple and compound interest
'''def calculate_interest(p,t,r):
    si=(p*r*t)/100
    ci=p*((1+r/100)**t)-p
    return si,ci
principle=100000
rate=5
time=3
si,ci=calculate_interest(principle,rate,time)
print(f"Simple interest is :{si}")
print(f"Compound interest is :{ci:.2f}")
'''

# Print ASCII  value of a character
'''char='A'
Ascii_value=ord(char)
print(f"The ASCII value of '{char}' is {Ascii_value}")

Ascii_value=65
char=chr(Ascii_value)
print(f"The character for ASCII {Ascii_value} is '{char}' ")
'''

# Swap two variables without a third
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print('a= ',a,'b= ',b)'''

# Reverse a list
'''list=[1,2,3,4,5]
output=[]
for i in list:
    output=[i]+output
print(output)'''

# Find largest/smallest/second largest element
'''x=[1,3,7,9,6,4,8,2,5]
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
print(x)
print(x[0])
print(x[-1])
print(x[-2])
'''

# Remove duplicates from a list
'''x=[1,2,5,3,4,2,4,5,1]
unique_words=list(set(x))
print(unique_words)'''

'''x=[1,2,5,7,9,3,6,2,1]
unique=[]
for i in x:
    if i not in unique:
        unique.append(i)
print(unique)
unique.sort()
print(unique)'''

# Count occurrences of an element
'''x=[1,2,3,1,3,4,5,6,8,1,5]
b=x.count(1)
print(b)'''

'''x=[1,2,3,1,3,4,5,6,8,1,5]
target=1
count=0
for i in x:
    if i==target:
       count=count+1
print(count)'''

'''x=[1,2,3,1,3,4,5,6,8,1,5]
frequency={}
for i in x:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)'''
# Break list into chunks of size N
'''x=[1,2,3,4,5,6,7,8,9]
N=3
chunks=[]
for i in range(0,len(x),N):
    chunk=x[i:i+N]
    chunks.append(chunk)
print(chunks)'''

# Rotate array elements
'''x=[1,2,3,4,5,6,7]
n=int(input('Enter how many elements you want to rotate :'))
r_type=input('Enter a element to rotate(LR/RR):')
if r_type=='RR':
    output=x[-n:]+x[:-n]
    print(output)
elif r_type=='LR':
    output=x[n:]+x[:n]
    print(output)
else:
    print('Choose correct option')'''


# Check if array is monotonic
'''def monotonic(arr):
    increasing=decreasing=True
    for i in range(1,len(arr)):
        if arr[i]>arr[i-1]:
            decreasing=False
        elif arr[i]<arr[i-1]:
            increasing=False
    return increasing or decreasing
print(monotonic([1,2,2,3]))
print(monotonic([5,4,4,2]))
print(monotonic([1,3,2]))'''


#  Find index of an element in a list
##x=["apple","banana","orange"]
##result=x.index('orange')
##print(result)

#  Find all indexes of a repeated element
##x=[1,2,3,2,4,2,5,6,2]
##indexes=[i for i,x in enumerate(x) if x==2]
##print(indexes)

# Find index of substring in a string
##x="Hello World"
##index=x.find('World')
##print(index)

##x=[1,2,3,4,5,6]
##indexes=list(range(len(x)))
##print(indexes)



# 🧮 Basic Math & Logic
# Add two numbers
'''def add(a,b):
    while b!=0:
        carry=a&b
        a=a^b
        b=carry<<1
    return a
print(add(5,3))'''

# Find factorial of a number
'''def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
res=factorial(5)
print(res)'''

# Check if a number is prime
'''def prime(num):
    for d in range(2,(num//2)+1):
        if num%d==0:
            print(False)
            break
    else:
        print(True)
num=int(input('Enter a number :'))
prime(num)'''
'''Generate Fibonacci sequence
- Calculate simple and compound interest
- Find GCD and LCM of two numbers
- Swap two variables without a third

# 🔢 Number & Digit Operations'''
# Reverse an integer
'''def reverse(n,result=0):
    s=-1 if n<0 else 1
    n=abs(n)
    if n==0:
        return s*result
    else:
        return reverse(n//10,result*10+n%10)
print(reverse(123))
print(reverse(-120))'''



    
''' Count digits in a number
- Check Armstrong number
- Check palindrome number
- Sum of digits in a number
- Find perfect numbers

📋 List & Array Manipulation
- Reverse a list
- Remove duplicates from a list
- Find second largest element
- Sort list using custom logic
- Break list into chunks of size N
- Count occurrences of an element
📐 Matrix Programs
- Add, subtract, and multiply matrices
- Transpose a matrix
- Diagonal sum of a matrix

📁 String Programs
- Check if a string is palindrome
- Remove punctuation from a string
- Count vowels and consonants
- Sort words alphabetically
- Find duplicate characters

📆 Date, Time & Utility
- Display calendar for a given month/year
- Generate random numbers
- Convert Celsius to Fahrenheit
- Convert decimal to binary, octal, hexadecimal

🧠 Recursion-Based
- Factorial using recursion
- Fibonacci using recursion
- Sum of natural numbers using recursion

🧪 Interview Favorites
- Nth Fibonacci number
- Print all prime numbers in a range
- Find ASCII value of a character
- Check leap year
- Find the largest among three numbers'''

# Demonstrates constructor, instance variables, and methods.
'''class calculator:
    def __init__(self,a,b):
        self.x=a
        self.y=b
    def addition(self):
        return self.x+self.y
    def multi(self):
        return self.x*self.y
obj1=calculator(10,20)
obj2=calculator(100,200)
print(obj1.addition())
print(obj2.addition())'''

# Shows encapsulation and method-based logic.
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self._marks=marks
    def get_grade(self):
        if self._marks>=90:
            return "A"
        elif self._marks>=70:
            return "B"
        else:
            return "C"

s1=student("raju",97)
print(s1.get_grade())'''

# Uses method overriding and dynamic dispatch.
'''class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

# Usage
shapes = [Circle(5), Square(4)]
for shape in shapes:
    print("Area:", shape.area())'''



































