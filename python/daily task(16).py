# 1. Write a Python generator function to yield all prime numbers up to a given number N.?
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

# 2. Write a Python generator function to yield the Fibonacci series up to N terms.?
'''def fibonacii_series():
    a,b=0,1
    for i in range(n-2):
        c=a+b
        a=b
        b=c
        yield c
n=int(input())
res=fibonacii_series()
for i1 in res:
    print(i1)'''

# 3. Write a Python program to square each number in a list using the map() function.?
#  Input: numbers = [1, 2, 3, 4, 5]
#  Output: [1, 4, 9, 16, 25]
'''x=[1,2,3,4,5]
res=list(map(lambda n:n**2,x))
print(res)'''



'''rows=5
for i in range(1,rows+1):
    for j in range(i):
        print((i+j)%2,end=" ")
    print()
#output:
1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1 '''



'''rows=5
num=1
for i in range(1,r5ows+1):
    for j in range(1,i+1):
        print(num,end=' ')
        num+=1
    print()
#output:
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 '''


# convert integer into tuple
a=input()
b=tuple(map(int,a.split(",")))
print(b)








