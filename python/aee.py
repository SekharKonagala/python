# is and ==
'''x=[1,2,3]
y=[1,2,3]
print(x==y)
print(x is y)

x=[1,2]
y=[1,2]
print(x==y)
print(x is y)

x=10
y=10
print(x==y)
print(x is y)'''

# Even or Odd
'''num=int(input('Enter a number :'))
if num>0 and num%2==0:
    print('Positive Even')
elif num>0 and num%2!=0:
    print('Positive Odd')
else:
    print('Other')'''

# in and notin
'''x=[10,20,'python',True,'vcube']
res=20 in x  
print(res)'''

# 1 to 100 even numbers
'''i=1
while i<=100:
    if i%2==0:
        print(i)
    i=i+1'''

# prime number
'''num=int(input('Enter a number :'))
cnt=0
d=1
while d<=num:
    if num%d==0:
        cnt=cnt+1
    d=d+1
if cnt==2:
    print('Prime')
else:
    print('False')'''

# nth prime number
'''n=5
p_cnt=0
i=1
while True:
    d=2
    while d<=(i//2)+1:
        if i%d==0:
            break
        d=d+1
    else:
        print(i)
        p_cnt=p_cnt+1
    if p_cnt==n:
        break
    i=i+1'''

# Break
'''i=1
while i<=10:
    print('Vcube')
    if i==5:
        break
    i=i+1 '''


# LCD
'''n1=int(input('Enter a number :'))
n2=int(input('Enter a number :'))
if n1<n2:
    small=n1
else:
    small=n2
d=2
while d<=small:
    if n1%d==0 and n2%d==0:
        print('LCD is',d)
        break
    d=d+1
else:
        print('NO LCD')'''

# GCD
'''n1=int(input('Enter a number :'))
n2=int(input('Enter a number :'))
if n1>n2:
    small=n2
else:
    small=n1
d=small
while d>=2:
    if n1%d==0 and n2%d==0:
        print('GCD id',d)
        break
        d=d-1
    else:
        print('NO GCD')'''

# Random
'''import random
while True:
    fix=random.randint(1,9)
    i=1
    while i<=3:
        guess=int(input('Enter a number :'))
        if guess==fix:
            print('YOU WON THE GAME')
        else:
            if guess>fix:
                print('YOUR GUESS IS BIT BIG')
            else:
                print('YOUR GUESS IS BIT SMALL')
            i=i+1
    else:
            print('YOU LOST THE GAME')
            ch=input('Do you need to play again(yes/no):')
            if ch==no:
                break
            print('GAME OVER')'''

# 1 to 100 primt numbers
'''num=2
while num<=100:
    d=2
    while d<=num//2:
        if num%d==0:
            break
        d=d+1
    else:
            print(num)
    num=num+1 '''

# 1st 100 prime numbers
'''cnt=0
num=2
while True:
    d=2
    while d<=num//2:
        if num%d==0:
            break
        d=d+1
    else:
        print(num)
        cnt=cnt+1
        if cnt==100:
            break
    num=num+1'''

# Sum of the digits
'''num=int(input('Enter a digits :'))
s=0
num=abs(num)
while num>0:
    t=num%10
    s=s+t
    num=num//10
print('Sum of digits is :',s)'''

# Febonacii series
'''n=int(input('Enter a number :'))
a,b=0,1
print(a,b,end='')
i=1
while i<=n-2:
    c=a+b
    print(c,end='')
    a=b
    b=c
    i=i+1 '''

# Check Febonacii
'''n=int(input('Enter a number :'))
a,b=0,1
while True:
    c=a+b
    if c==n:
        print('Febonacii')
        break
    elif c>n:
        print('Not a Febonacii')
        break
    a=b
    b=c '''
# No.of digits in the given number
'''n=int(input('Enter a number :'))
if n<0:
    print('acd')
else:
    cnt=0
    while n>0:
        n=n//10
        cnt=cnt+1
    print('No.of digits in the given number is :',cnt)'''


# Factorial of a number
'''n=int(input('Enter a number :'))
f=1
while n>=1:
    f=f*n
    n=n-1
print(f)'''

# Strong number
'''num=int(input('Enter a number :'))
s=0
bkp=num
while num>0:
    t=num%10
    f=1
    while t>1:
        f=f*t
        t=t-1
    s=s+f
    num=num//10
if s==bkp:
    print('Strong')
else:
    print('Not strong')'''

# Swapping
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print('a',a,'b',b)'''

# Reverse a number
'''n=int(input('Enter a number :'))
rev=0
while n>0:
    t=n%10
    rev=rev*10+t
    n=n//10
print(rev) '''

# Palindrome
'''n=int(input('Enter a number :'))
bkp=n
rev=0
while n>0:
    t=n%10
    rev=rev*10+t
    n=n//10
if bkp==rev:
    print('Palindrome')
else:
    print('Not a palindrome')'''

# Decimal to binary
'''num=10
while num>0:
    r=num%2
    print(r)
    num=num//2 '''

# Maximum value
'''x=[10,5,15,16,3,2,1]
max_value=0
for i in x:
    if i>max_value:
        max_value=i
print(max_value)'''

'''x=[10,5,15,16,3,2,1]
first=float('-inf')
second=float('-inf')
for i in x:
    if i>first:
        second=first
        first=i
    if i>second and i<first:
        second=i
print('first',first,'second',second)'''



# Method overriding
#
'''class Animal:
    def sound(self):
        print('It is info1')
class Dog(Animal):
    def sound(self):
        print('It is info2')
class Cat(Animal):
    def sound(self):
        print('It is info3')
a=Animal()
d=Dog()
c=Cat()
a.sound()
d.sound()
c.sound()'''

# Single Inheritance
# 
'''class Animal:
    def speak(self):
        print('Normal Sound')
class Dog(Animal):
    def bark(self):
        print('Meow Meow')
obj=Dog()
obj.speak()
obj.bark()'''

# Multilevel Inheritance
# 
'''class grandparent:
    def info(self):
        print('It is grand parent class')
class parent(grandparent):
    def info1(self):
        print('It is parent class')
class child(parent):
    def info2(self):
        print('It is child class')
obj=child()
obj.info()
obj.info1()
obj.info2()'''


# Multiple Inheritance
# 
'''class father:
    def info1(self):
        print('It is info1')
class mother:
    def info2(self):
        print('It is info2')
class child(father,mother):
    def info3(self):
        print('It is info3')
obj=child()
obj.info1()
obj.info2()
obj.info3()'''


# Missing number in a list
'''x=[1,2,3,5,6]
print(sum(range(1,7))-sum(x))'''



# Print odd numbers from 1 to 50
'''i=1
while i<=50:
    if i%2!=0:
        print(i)
    i=i+1'''

# Sum of first N natural numbers
'''n=int(input('Enter a number:'))
i=1
s=0
while i<=n:
    s+=i
    i+=1
print("Sum =",s)'''

# Reverse a number
'''n=int(input('Enter a number:'))
rev=0
while n>0:
    t=n%10
    rev=rev*10+t
    n=n//10
print("reverse:",rev)'''

# Count a digits in a number
'''n=int(input('Enter a number:'))
cnt=0
while n>0:
    n=n//10
    cnt=cnt+1
print("count:",cnt)'''


# Strong number
'''import math
num=int(input('Enterb a number:'))
s=0
bkp=num
while bkp>0:
    t=bkp%10
    s+=math.factorial(t)
    bkp=bkp//10
if s==num:
    print('Strong')
else:
    print('Not a strong')'''

# Strong number
'''num=int(input('Enterb a number:'))
s=0
bkp=num
while num>0:
    t=num%10
    f=1
    while t>1:
        f=f*t
        t=t-1
    s=s+f
    num=num//10
if s==bkp:
     print('Strong')
else:
    print('Not a strong')'''

# Amstrong number
'''num=int(input('Enterb a number:'))
s=0
bkp=num
while num>0:
    t=num%10
    s=s+t**3
    num=num//10
if s==bkp:
     print('Amstrong')
else:
    print('Not a Amstrong')'''

# Print multiplication table
'''n=int(input('Enter a number:'))
i=1
while i<=10:
    print(n,"*",i,"=",n*i)
    i=i+1'''

# Palindrome
'''num=int(input('Enter a number:'))
temp=num
rev=0
while temp>0:
    t=temp%10
    rev=rev*10+t
    temp=temp//10
if rev==num:
    print('Palindrome')
else:
    print('Not a palindrome')'''

# Factorial
'''num=int(input('Enter a number:'))
f=1
while num>0:
    f=f*num
    num=num-1
print("factorial =",f)'''

# Sum of digits
'''num=int(input('Enter a number:'))
s=0
while num>0:
    t=num%10
    s=s+t
    num=num//10
print('Sum of digits :',s)'''

# Reverse a number
'''num=int(input('Enter a number:'))
rev=0
while num>0:
    t=num%10
    rev=rev*10+t
    num=num//10
print('reverse :',rev)'''

# Reverse a string
'''a = input('Enter a string:')
rev=""
for ch in a:
    rev=ch+rev
print(rev)'''

'''def reverse(S):
    rev=''
    for ch in s:
        rev=ch+rev
    return rev
s='chanti'
print(reverse(s))'''

# Square Star Pattern
'''n=5
for i in range(n):
    for j in range(n):  
        print("* ",end='')   
    print()'''

# Right Triangle Pattern  
'''n=5
for i in range(1,n+1):
    print("*" *i)'''


# Inverted Right Triangle
'''n=5
for i in range(n,0,-1):
    print("*" *i)'''

# Pyramid Pattern
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))'''


# Inverted Pyramid
'''n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))'''


# Diamond Pattern
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
for j in range(n,0,-1):
    print(" "*(n-j)+"*"*(2*j-1))'''

# Hollow Square
'''n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end='')
        else:
            print(" ",end='')
    print()'''

# Right Triangle – Incremental Numbers
'''n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()'''

'''n=5
for i in range(1,n+1):
    print(str(i)*i)# print((str(i)+" ")*i)
'''

# Number Pyramid
'''
    1
   121
  12321
 1234321
123454321
'''
'''n=5
for i in range(1,n+1):
    print(" "*(n-i),end='')
    for j in range(1,i+1):
        print(j,end='')
    for j in range(i-1,0,-1):
        print(j,end='')
    print()'''

# Sum of all elements
'''x=[10,20,30,40]
total=0
for num in x:
    total+=num
print("Sum=",total)'''

'''from functools import reduce
x=[1,2,3,4,5,6]
res=reduce(lambda a,b:a+b,x)
print(res)'''

# Reverse a list (without using reverse())
'''x=[1,2,3,4]
output=[]
for i in x:
    output=[i]+output
print(output)'''

# Remove duplicates from a list

'''x = [1, 2, 2, 3, 4, 4, 5]
output=list(set(x))
print(output)'''

'''def duplicates(lst):
    result=[]
    for item in lst:
        found=False
        for unique in result:
            if item==unique:
                found=True
        if not found:
            result.append(item)
    return result

print(duplicates([1, 2, 2, 3, 4, 4, 5]))'''


# Find the duplicates
'''nums=[1,2,3,2,4,1,4]
res=[x for x in set(nums)if nums.count(x)>1]
print(res)'''




























































































































































