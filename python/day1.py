# DAY1 -6&9

# print 10 times
'''i=1
while i<=10:
    print('Python')
    i=i+1
else:
    print('End of the loop')'''

# print 5 times
'''i=1
while i<=10:
    print('Vcube')
    if i==5:
      break
    i=i+1

print('End of the loop')'''


'''i=1
while i<=5:
    print('rama')
    i=i+1'''
'''i=1
while i<=10:
    print('rama')
    
    i=i+2'''
# 1 to 10 numbers
'''i=1
while i<=10:
    print(i)
    i=i+1'''

# 10 to 1 numbers
'''i=10
while i>=1:
    print(i)
    i=i-1'''
# 1 to 10 even numbers
'''i=1
while i<=10:
    if i%2==0:
        print(i)
    i=i+1'''
# 1 to 100 even numbers
'''i=1
while i<=100:
    if i%2==0:
        print(i)
    i=i+1'''
# odd numbers
'''i=1
while i<=10:
    if i%2!=0:
        print(i)
    i=i+1'''
# prime number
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
    print('not prime')'''

# Decision making statements
'''num=int(input('Enter a number:'))
if num%3==0 and num%5==0:
    print('FizzBuzz')
elif num%3==0:
    print('Fizz')
elif num%5==0:
    print('Buzz')
else:
    print('Invalid')'''
# Positive even/odd/other
'''num=int(input('Enter a number:'))
if num>0 and num%2==0:
    print('Positive even')
elif num>0 and num%2!=0:
    print('Positive odd')
else:
    print('Other')'''

'''num=int(input('Enter a number:'))
if num>0:
    if num%2==0:
        print('Positive even')
    else:
        print('Positive odd')
else:
        print('Other')'''

# nth prime numbers
'''n=44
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

# LCD
'''n1=int(input('Enter a first number:'))
n2=int(input('Enter a second number:'))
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
'''n1=int(input('Enter a first number:'))
n2=int(input('Enter a second number:'))
if n1>n2:
    small=n2
else:
    small=n1
d=small
while d>=2:
    if n1%d==0 and n2%d==0:
        print('GCD is',d)
        break
    d=d-1
else:
        print('NO GCD')'''

# Guessing Number
'''import random
fix=random.randint(1,9)
i=1
while i<=3:
    guess=int(input('Enter a number:'))
    if guess==fix:
        print('You won the game')
        break
    else:
        print('Wrong guess')
    i=i+1
else:
    print('You lost the game')
    print('Game over')'''

# Nested loops.
'''i=1
while i<=3:
    print('Python')
    j=1
    while j<=3:
        print('AI')
        j=j+1
        i=i+1'''
'''i=1
while i<=3:
    print('python ',end='')
    j=1
    while j<=3:
        if j<3:
            print('AI,',end='')
        else:
            print('AI')
        j=j+1
    i=i+1'''

'''i=1
while i<=3:
    print('Vcube ',end='')
    j=1
    while j<=i:
        if j<i:
           print('AI,',end='')
        else:
            print('AI')
        j=j+1
    i=i+1'''
# Decimal to Binary
'''num=10
output=' '
while num>0:
    r=num%2
    output=str(r)+output
    num=num//2
    print(r)'''

# DECIMAL TO ROMAN
'''roman=['c','xc','l','xl','X','IX','V','IV','I',]
decimal=[100,90,50,40,10,9,5,4,1]
num=int(input('enter a number:'))
for d in decimal:
    q=num//d
    if q>0:
        idx=decimal.index(d)
        print(roman[idx]*q,end='')
        num=num%d'''

# Divisible by 2 and 3
'''i=1
while i<=30:
    if i%2==0 and i%3==0:
        print(i)
    i=i+1'''

#  check divisible with 2 and 3
'''n=int(input('Enter a number:'))
if n%2==0 and n%3==0:
    print(f"{n} is divisible by both 2 and 3.")
else:
    print(f"{n} is not divisible by both 2 and 3.")'''
# Divisible by 2 and 3
'''while True:
    n=int(input('enter a numnber:'))
    if n%2==0 and n%3==0:
        print('number is divisible by both 2&3')
    else:
        print('not divisible')'''

# Repeated input until valid.    
'''while True:
    n=int(input('Enter a number :'))
    if n%2==0 and n%3==0:
        print(f"{n} is valid")
    else:
        print('Try again')'''

# Generate All Numbers ≤ n Divisible by 2 and 3
'''n=int(input('Enter a number:'))
i=1
while i<=n:
    if i%2==0 and i%3==0:
        print(i)
    i=i+1'''
# Remove duplicates
'''data=[6,5,3,4,5,6,2,5]
unique_elements=list(set(data))
print(unique_elements) '''                   

# Count of even numbers
'''x=[2,7,4,9,6,11,15]
count=0
for num in x:
   if num%2==0:#if num%2!=0:
      count+=1
print('count of even numbers',count)#odd(same as even)'''

# Title
'''a="the planet earth"
print(a.title())'''

# nth even febonacii
'''n=int(input('enter n value:'))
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
# Factorial of a number
'''n=int(input('enter a number:'))
f=1
for i in range(n,0,-1):
    f*=i
print("factorial is",f)'''

































