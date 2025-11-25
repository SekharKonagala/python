# GCD
'''n1=int(input("Enter a number:"))
n2=int(input("Enter a number:"))
if n1>n2:
    small=n2
else:
    small=n1
d=small
while d>=2:
    if n1%d==0 and n2%d==0:
        print('GCD is', d)
        break
    d=d-1
else:
    print('NO GCD')'''

# GCD using recursive function
'''def gcd(a,b):
    if b==0:
        return a
    else:
        return gcd(b,a%b)
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
res=gcd(a,b)
print(res)'''

# Addition of two numbers in oops
'''class First:
    def __init__(self,a,b):
        self.x=a
        self.y=b
    def add(self):
        return self.x+self.y
    def mul(self):
        return self.x*self.y
obj1=First(10,20)
obj2=First(100,200)
print(obj1.add())
print(obj2.add())
obj1=First(10,20)
Obj2=First(100,200)
print(obj1.mul())
print(obj2.mul())'''

# convert all string into a upper case using map()
'''x=['apple','banana','cherry']
res=list(map(lambda n:n.upper(),x))
print(res)'''

# Using Normal in functions. convert to uppercase
'''def f(x):
    k=[]
    for i in x:
        r=i.swapcase()
        k+=[r]
    return k
x=['apple','banana','cherry']
res=f(x)
print(res)'''

# using functions and map().convert to uppercase
'''def fun(x):
    r=list(map(lambda n:n.upper(),x))
    return r
x=['apple','banana','cherry']
res=fun(x)
print(res)'''

# longest substring
'''def f(k):
    h=''
    for i in k:
        if i not in h:
           h+=i
    return h
s='abcabcbb'
res=f(s)
print(res)'''

# palindrome using functions
'''def fun(x):
    k=[]
    for i in x:
        if i==i[::-1]:
            k.append(i)
    return k
x=['madam','racecar','hello','noon','python']
res=fun(x)
print(res)'''

# palindrome using filter
'''x=['madam','racecar','hello','noon','python']
res=list(filter(lambda n:n[::-1]==n,x))
print(res)'''


# using function and filter
'''def fun(x):
    k=[]
    res=list(filter(lambda n:n[::-1]==n,x))
    k+=res
    return k
x=['madam','racecar','hello','noon','python']
res=fun(x)
print(res)'''

# Eassy method
'''def fun(x):
    res=list(filter(lambda n:n[::-1]==n,x))
    return res
x=['madam','racecar','hello','noon','python']
res=fun(x)
print(res)'''

# write a python function to group a list of words into anagrams using a dictionary.
# input=["bat","tab","cat","act","tac"]
# output={'abt':['bat','tab'],'act':['cat','act','tac']}
'''def anagrams(words):
    anagram={}
    for word in words:
        key=''.join(sorted(word))
        if key in anagram:
            anagram[key].append(word)
        else:
            anagram[key]=[word]
    return anagram
words=["bat","tab","cat","act","tac"]
results=anagrams(words)
print(results)'''
                                
# 1. Write a python function to replace empty sublists ([]) with 0 and flatten the entire structure into a single list.?
#       Input: [1, [2, 4], 6, [], [7, 8], [], 10]
#       Output: [1, 2, 4, 6, 0, 7, 8, 0, 10]
# 2. Write a Python function to find the longest substring without repeating characters.
#       Input: s = "abcdcsdijs"
#       Output: "abcd"
'''def f(k):
    h=''
    for i in k:
        if i not in h:
            h+=i
    return h
s="abcdcsdijs"
res=f(s)
print(res)'''
# 3. Write a Python program to iterate through a list using an iterator object and a for loop.?
#         Input: words = ["apple", "banana", "cherry"]
#         Output: apple  
#                  banana  
#                  cherry

'''x=["apple", "banana", "cherry"]
it=iter(x)
print(it)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)'''

     



# Prime number
'''def prime_numbers():
    for i in range(1,n+1):
        for j in range(2,int(i**0.5)+1):
            if i%j==0:
                break
        else:
                yield i
n=int(input())
for d in prime_numbers():
   print(d)'''





    




















    
