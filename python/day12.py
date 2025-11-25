# if,elif,else
'''num=int(input('Enter a number:'))
if num%3==0 and num%5==0:
    print('FizzBuzz')
elif num%3==0:
    print('Fizz')
elif num%5==0:
    print('Buzz')
else:
    print('other')'''

# Biggest among 3 numbers
'''n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
n3=int(input('Enter a number:'))
if n1>n2 and n1>n3:
    print('Biggest is',n1)
elif n2>n1 and n2>n3:
    print('Biggest is',n2)
else:
    print('Biggest is',n3)'''

# Positive even and positive odd
'''num=int(input('Enter a number:'))
if  num>0:
    if num%2==0:
        print('POsitive even')
    elif num%2!=0:
        print('Positive odd')
else:
    print('others')'''

# membership operator(in&notin)
# In
'''x=[10,20,'vcube',True,'python']
res=20 in x
print(res)'''

# Not In
'''x=[10,20,'vcube',True,'python']
res=20 not in x
print(res)'''

# Pass or Fail
'''passed=['A1','B1','P3','F6','K8','U9']
hallticket=input('Enter a number:')
if hallticket in passed:
    print('You are great')
    print('Passed')
else:
    print('Failures are bulding stones for your success')
    print('failed')'''

# 1 to 100 even numbers
'''i=1
while i<=100:
    if i%2==0:
        print(i)
    i=i+1'''

# Prime number
'''num=int(input('Enter a number:'))
cnt=0
d=1
while d<=num:
    if num%d==0:
        cnt=cnt+1
    d=d+1
if cnt==2:
    print('prime')
else:
    print('Not prime')'''

# Nth Prime number
'''n=int(input('Enter a number:'))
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
    if i==7:
        break
    i=i+1'''

'''i=1
while i<=10:
    print('Vcube')
    i=i+1
else:
    print('End of the block')

i=1
while i<=10:
    print('Vcube')
    if i==5:
        break
    i=i+1
else:
    print('End of the block')'''

# check even or odd
'''n=int(input('Enter a number:'))
print("Even" if n%2==0 else "Odd")'''

# Reverse a string
'''def reverse_string(s):
    return s[::-1]
res=reverse_string('raju')
print(res)'''

# factorial of a number
'''def factorial(n):
    result=1
    for i in range(2,n+1):
        result*=i
    return result
res=factorial(5)
print(res)'''

# Find largest number
'''def largest(numbers):
    return max(numbers)
res=largest([12,13,56,58,59])
print(res)'''



# create a decerator that check the given password is strong password or not
'''import re
from functools import wraps

def strong_password_required(func):
    @wraps(func)
    def wrapper(password, *args, **kwargs):
        # Check password strength
        if not isinstance(password, str):
            raise ValueError("Password must be a string.")
        if len(password) < 8:
            raise ValueError("Password too short. Minimum 8 characters required.")
        if not re.search(r"[A-Z]", password):
            raise ValueError("Password must contain at least one uppercase letter.")
        if not re.search(r"[a-z]", password):
            raise ValueError("Password must contain at least one lowercase letter.")
        if not re.search(r"\d", password):
            raise ValueError("Password must contain at least one digit.")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            raise ValueError("Password must contain at least one special character.")

        return func(password, *args, **kwargs)
    return wrapper
@strong_password_required
def store_password(password):
    print("Password is strong. Storing safely...")

store_password("StrongP@ss123")  
store_password("weak")'''


# LCD
'''n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1<n2:
    small=n1
else:
    small=n2
d=2
while d<=small:
    if n1%2==0 and n2%2==0:
        print('LCD is',d)
        break
    d=d+1
else:
    print('NO LCD')'''

# GCD
'''n1=int(input('Enter a number:'))
n2=int(input('Enter a number:'))
if n1>n2:
    small=n2
else:
    small=n1
d=small
while d>=2:
    if n1%2==0 and n2%2==0:
        print('GCD is',d)
        break
    d=d-1
else:
    print('GCD is',d)'''

#  Sum of digits
'''num=int(input('Enter a number:'))
s=0
while True:
    t=num%10
    s=s+t
    num=num//10
    if num==0:
        break
print('Sum of digits is',s)'''

# Febonacii series
'''n=int(input('Enter how many series you want:'))
a=0
b=1
print(a,b,end='')
i=1
while i<=n-2:
    c=a+b
    print(c,end='')
    a=b
    b=c
    i=i+1'''

# Check febonacii number or not
'''n=int(input('Enter a number:'))
a=0
b=1
while True:
    c=a+b
    if c==n:
        print('It is a febonacii number')
        break
    elif c>n:
        print('It is not a febonacii number')
        break
    a=b
    b=c'''

# Nth even febonacii number
'''n=int(input('Enter a number:'))
cnt=0
a=0
b=1
while True:
    c=a+b
    if c%2==0:
        cnt=cnt+1
        if cnt==n:
          print(c)
          break
    a=b
    b=c'''

# No of digits in a given number
'''n = int(input('Enter a number:'))
if n < 0:
    print('Please enter a non-negative number.')
else:
    cnt = 0
    while n > 0:
        n = n // 10
        cnt += 1
    print('No of digits in given number is', cnt)'''

# Perfect number
'''n=int(input('Enter a number:'))
s=0
d=1
while d<=n//2:
    if n%d==0:
        s=s+d
    d=d+1
if s==n:
    print('Perfect')
else:
    print('Not perfect')'''

# Maximum value
'''x=[10,5,15,16,3,2,1]
max_value=0
for i in x:
    if i>max_value:
        max_value=i
print(max_value)'''

# Maximum value(first,second)
'''x=[10,5,15,16,3,2,1]
first=float('-inf')
second=float('-inf')
for i in x:
    if i>first:
        second=first
        first=i
print('first=',first,'second=',second)'''

'''x=[10,5,15,16,3,2,1]
first=float('-inf')
second=float('-inf')
for i in x:
    if i>first:
        second=first
        first=i
    if i>second and i<first:
       second=i
print('first=',first,'second=',second)'''

# Zip
'''x=[10,20,30]
y=['a','b','c']
for i in zip(x,y):
    print(i)'''

# Shallow copy
'''x=[1,2,3]
y=x
print(x)
print(y)
print(id(x))
print(id(y))
x.append(100)
print(x)
print(y)'''

# Deep copy
'''x=[1,2,3]
y=[]
y.extend(x)
print(x)
print(y)
print(id(x))
print(id(y))
x.append(100)
print(x)
print(y)'''

# list reverse
'''x=[1,2,3,4,5]
output=[]
for i in x:
    output=[i]+output
print(output)'''

# list sort
'''x=[2,5,8,0,9,3,7,8,4,7,7]
x.sort()
print(x)'''

# Longest word
'''s="python is a powerful programming language"
words=s.split()
res=' '
for word in words:
    if len(word)>len(res):
        res=word
print(res)'''

# Palindrome (number)
'''num=int(input('enter a number:'))
bkp=num
rev=0
while num>0:
    t=num%10
    rev=rev*10+t
    num=num//10
if rev==bkp:
    print('palindrome')
else:
    print('not palindrome')'''

# Perfect number
'''num=1
while True:
    s=0
    d=1
    while d<=num//2:
        if num%d==0:
            s+=d
        d+=1
    if s==num:
        print(num)
    num=num+1'''
 
# Built in string methods
'''methods=[method for method in dir(str)if callable(getattr(str,method))and not method.startswith("__")]
print("built-in string methods in python:\n")
for method in methods:
    print(method)'''


# Sort only numbers
'''a = [30, 'python', 50, 80, 30, 'vcube', 20, 60, 'kphb', 10]
numbers = [x for x in a if isinstance(x, (int, float))]
numbers.sort()
print("sorted numbers only:", numbers)'''

# Sort all elements as strings
'''a = [30, 'python', 50, 80, 30, 'vcube', 20, 60, 'kphb', 10]
a = sorted(map(str, a))
print("sorted all as strings:", a)'''

# Seperate and sort each type
'''a = [30, 'python', 50, 80, 30, 'vcube', 20, 60, 'kphb', 10]
numbers = sorted([x for x in a if isinstance(x, (int, float))])
strings = sorted([x for x in a if isinstance(x, str)])
print("sorted numbers:", numbers)
print("sorted strings:", strings)'''

# sum of odd numbers from 1ton
'''n=int(input('enter a number:'))
print(sum(range(1,n+1,2)))'''

# Reverse a string without using slicing or loops
'''def reverse(s):
    if len(s)==0:
        return s
    return reverse(s[1:])+s[0]
print(reverse("Apple"))'''

# To find max number
'''a,b,c=3,7,5
print(max([a,b,c]))'''

'''a,b,c=3,7,5
if a>b and a>c:
    print(a)
elif b>c and b>a:
    print(b)
else:
    print(c)'''

# walrus palindrome
'''a=input('enter a number:')
res='palindrome' if a==a[::-1] else 'not palindrome'
print(res)'''

# Vowel count
'''s="Hello World"
vowels='aeiouAEIOU'
vowel_count=sum([1 for char in s if char in vowels])
print("vowel count:",vowel_count)'''

# find prime nummers
'''def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

x = [1, 2, [3, 4, [5], 6], 7]
flat_x = flatten(x)
primes = [num for num in flat_x if is_prime(num)]
print(primes)'''










