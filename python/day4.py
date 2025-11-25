# Day4 - 17&18

'''x={'z':24,'a':35,'g':78,'c':20}
output={k:v for k,v in sorted(list(x.items()),key=lambda y:y[0])}#[1]
print(output)'''

# Recursive function
'''x=[1,2,[3,4,5,[6,7,[8,9,0]]]]
def display(y):
    for i in y:
        if type(i)==list:
            display(i)
        else:
            print(i)
display(x)'''

'''def display():
    x=1
    print(x)
    x=x+1
    display()
display()'''

'''x=1
def display():
    global x
    print(x)
    x=x+1
    display()
display()'''

# print 1 to 10
'''x=1
def display():
    global x
    print(x)
    if x==10:
        return
    x=x+1
    display()
display()'''

# another model print 1 to 10
'''def display(x=1):
    print(x)
    if x==10:
        return
    display(x+1)
display()'''


'''x=[1,2,3]
def display(y):
    y=y+[100]
display(x)
print(x)'''

'''x=[1,2,3]
def display(y):
    y+=[100]
display(x)
print(x)'''

# Factorial of a number(using recursive number)
'''def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
result=factorial(5)
print(result)'''

# Prime check using recursive
'''def isprime(num,d=2):
    if num%d==0:
        return False
    elif d<num//2:
        return isprime(num,d+1)
    else:
        return True
res=isprime(11)
print(res)'''


#54321012345
'''def display(n):
    print(n,end="")
    if n==0:
        return
    display(n-1)
    print(n,end="")
display(5)'''

# Check number in a list or not(Binary Search)
'''x=[1,2,3,4,5,6,7,8,9,10]
x.sort()
ele=9
def binarysearch(y,element,s,e):
    middle=(s+e)//2
    if s>e:
        return False
    elif x[middle]==element:
        return True
    elif x[middle]<element:
        return binarysearch(y,element,middle+1,e)
    elif x[middle]>element:
        return binarysearch(y,element,s,middle-1)
    else:
        pass
res=binarysearch(x,ele,0,len(x)-1)
print(res)'''
        





























    











