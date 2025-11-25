# Generator(return)
##def genexp():
##    print('First value')
##    return 10
##    print('Second value')
##    return 20
##    print('Third value')
##    return 30
##result=genexp()
##print(result)

# Generator(Yield)
'''def genexp():
    print('First value')
    yield 10
    print('Second value')
    yield 20
    print('Third value')
    yield 30
result=genexp()
print(result)'''

##def genexp():
##    print('First value')
##    yield 10
##    print('Second value')
##    yield 20
##    print('Third value')
##    yield 30
##for i in genexp():
##    print("Inside Loop")
##    print(i)

'''def outerfun():
    print("Chirenjeevi")
    def innerfun():
        print("Balayya")
        return 10
    return innerfun()
fun=outerfun()
print(fun)
fun()'''

#write a function to generate the febonacci series up to n terms
#Normal way
'''n=int(input("how many number series you want:"))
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

# Using functions
'''def generate_febonacci():
    a,b=0,1
    print(a,b,end=' ')
    for i in range(n-2):
        c=a+b
        print(c,end=' ')
        a,b=b,c
n=int(input("How many number series you want:"))
if n<2:
      print("Enter a number greater than 1:")
else:
    generate_febonacci()'''

# Write a function to check whether a number is a perfect number or not.
'''num=int(input("Enter a number:"))
s=0
d=1
while d<=num//2:
    if num%d==0:
        s=s+d
    d=d+1
if s==num:
    print('Perfect')
else:
    print('Not a Perfect')'''

# Using Functions
'''def is_perfect_number(num):
    if num < 2:
        return False
    sum = 1
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            sum += i
    return sum == num
n = int(input("Enter a number : "))
if is_perfect_number(n):
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number.")'''


# find longest word
'''def find_longest_word(word_list):
    longest = max(word_list, key=len)
    return longest

words = ['sita', 'rama', 'hanuman', 'gopi']
longest_word = find_longest_word(words)

print("The longest word is:", longest_word)'''

# write a function to print all prime numbers between two numbers.
# Normal way
'''num=int(input("Enter a number:"))
cnt=0
d=1
while d<=num:
    if num%d==0:
        cnt=cnt+1
    d=d+1
if cnt==2:
    print("Prime")
else:
    print("Not prime")'''

# Using functions
'''def is_prime(num):
    cnt=0
    d=1
    while d<=num: 
        if num%d==0:
            cnt+=1
        d+=1
    if cnt==2:
        return True
    else:
        return False
number=int(input("Enter a number:"))
if is_prime(number):
   print("Prime")
else:
    print("Not prime")'''

# Print 10 to 50 prime numbers
'''def print_primes(start, end):
    for num in range(start, end + 1):
        if num < 2:
            continue
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                break
        else:
            print(num)
print_primes(10,50)'''

#write a function to reverse a string without using built-in functions like[::1],reversed().

'''def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

print(reverse_string("hello"))'''



















