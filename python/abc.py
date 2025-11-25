# write a python program to shift all the zeros to last in the given list without using new list.?
# i/p:[1,0,3,6,8,0,2,0,0,4,5] output:[1,3,6,8,2,4,5,0,0,0,0]
'''x=[1,0,3,6,8,0,2,0,0,4,5]
count=0
for i in range(len(x)):
    if x[i]!=0:
        x[count]=x[i]
        count=count+1
for i in range(count,len(x)):
    x[i]=0
print(x)'''


# add,sub,div,mul
'''print(int(eval(input("enter"))))'''

# Remove 20,40
'''a=[10,20,30,40,50]
for i in a:
    a.remove(i)
print(a)'''

# Hello world
'''import sys
sys.stdout.write("hello world!\n")'''

# 1 to 10 numbers
'''print(*range(1,11))'''

#check even or odd without using (%)
'''def even_or_odd(num):
    if(num&1)==0:
        return f"{num}is even"
    else:
        return f"{num}is odd"
a=int(input("Enter a number:"))
print(even_or_odd(a))'''

# check year is leap year or not
'''def is_divisible(x, y):
    return (x // y) * y == x

def is_leap_year(year):
    return (is_divisible(year, 4) and not is_divisible(year, 100)) or is_divisible(year, 400)

year=int(input("Enter a year:"))
if is_leap_year(year):
    print(f"{year}is leap year")
else:
     print(f"{year}is not leap year")'''

# Reverse a number
'''num = int(input("Enter a number: "))
reversed_num = 0
while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num = num//10
print("Reversed number:", reversed_num)'''


# Highest value(max value)
'''x=[10,5,8,22,30]
max_value=0
for i in x:
    if i>max_value:
       max_value=i
print(max_value)'''

'''x=[10,5,8,22,30]
print(max(x)) # min(x)'''

# linear search(check value is not are there)
'''x=[1,2,3,4,5,6,7,8,9]
res=8 in x
print(res)'''

# list comprehension
# output:x=[1,2,3,4,5,6,7,8,9,10]
'''output=[]
for i in range(1,11):
   output.append(i)
print(output)'''

# Convert it into single list

##x = [1, 2, [3, 4], 5, 6]
##y = []
##for sub_list in x:
##    if isinstance(sub_list, list):
##        y.extend(sub_list)
##    else:
##        y.append(sub_list)
##print(y)


##a=[[1,2],[3,4],[5,6]]
##b=[]
##for sub_list in a:
##    b.extend(sub_list)
##print(b)

# FEBONACII SERIES
'''def febonacii(n):
    a,b=0,1
    for i in range(n):
        print(a,end='')
        a,b=b,a+b
n=int(input('Enter the number :'))
febonacii(n)'''


# REVERSE A STRING WITHOUT USING BUILT-IN-METHODS
'''def reverse(s):
    rev_str=''
    for char in s:
        rev_str=char+rev_str
    return rev_str
print(reverse('Hello'))'''


# given a list of numbers write a function to return the frequency of each number
'''def frequency(numbers):
    freq={}
    for num in numbers:
        freq[num]=freq.get(num,0)+1
    return freq
numbers=[1,4,5,3,3,8,6,4]
res=frequency(numbers)
print(res)'''

##def add_to_list(val,lst=[]):
##    lst.append(val)
##    return lst
##print(add_to_list(1))
##print(add_to_list(2))


##a=[1,2,3,4,5]
##print(a[2:4])
##print(a[10:1])

# write a function to check whether a string is a palindrome
'''def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]
print(is_palindrome("Racecar"))       
print(is_palindrome("hello world"))'''

# MERGE TWO DICTIONARIES
'''d1={'a':12,'b':26}
d2={'b':23,'d':24}
c={}
for key in d1:
    c[key]=d1[key]
for key in d2:
    c[key]=d2[key]
print(c)'''



# without using a built in methods,implement a function to remove duplicates from a list
'''def remove_duplicates(lst):
    result = []
    for item in lst:
        found = False
        for unique in result:
            if item == unique:
                found = True
                break
        if not found:
            result.append(item)
    return result
print(remove_duplicates([1, 2, 2, 3, 1, 4, 3]))'''  

# given two list,find the common elements and return them in a new list without duplicates.
# list1=[1,2,3,4,5]
# list2=[4,5,6,7,8]

'''list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = list(set(list1) & set(list2))
print(common)'''


# Z-Pattern
'''n=int(input('Enter a number:'))
i=1
star='*'
space=' '
while i<=n:
    if i==1 or i==n:
        print(star *n)
    else:
        print(space*(n-i),star,space*(i-1),sep='')
    i=i+1'''


# UPPER CASE
'''s="we are good students"
output= ''
for ch in s:
    a_code = ord(ch)
    if a_code >= 97 and a_code <= 122:
       output = output+chr(a_code - 32)
    else:
        output = output+ch
print(output)'''

#unpacking
##x=[10,20,'rama',True,'vcube',11.3]
##*a,b,c=x
##print('a=',a,'b=',b,'c=',c)


# TUPLE CHECK
'''t=(1,2,3,4)
x=t[:]
print(x)
print(t)
print(id(t))
print(id(x))'''

# Remove duplicates
##x=[1,2,3,1,4,5,2,7,3]
##b=list(set(x))
##print(b)

##x=[1,2,3,4,5,6]
##output=x[-2:-5]
##print(output)

# Count the characters without using count
##s="apple"
##b={}
##for char in s:
##   if char in b:
##      b[char]+=1
##   else:
##        b[char]=1
##print(b)

# Count the indexs
'''x=[1,2,'rama','sita',11]
for i in range(len(x)):
    print(f"Index of {x[i]} is {i}")'''

# Print hello world without using print    
##import sys
##sys.stdout.write('hello world')


# longest consecutive subsequence arr=[100,4,200,1,3,2]
'''arr = [100, 4, 200, 1, 3, 2]
num_set = set(arr)
longest = 0

for num in num_set:
    if num - 1 not in num_set:  # start of a sequence
        current = num
        streak = 1
        while current + 1 in num_set:
            current += 1
            streak += 1
        longest = max(longest, streak)

print("Longest consecutive subsequence length:", longest)'''


# reverse a string
'''def reverse_string(s):
    reverse_str=''
    for char in s:
        reverse_str=char+reverse_str
    return reverse_str
s='chanti'
print(reverse_string(s))'''

s="sekhar"
p=.join(reversed(s))
print(p)



























