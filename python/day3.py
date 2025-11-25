# DAY3 - 13&16

# Decorator
'''def decfun(fun):
    def innerfun(a,b):
        if a<b:
            output=fun(b,a)
        else:
            output=fun(a,b)
        return output
    return innerfun
@decfun
def divide(x,y):
    z=x//y
    return z
res=divide(2,10)
print(res)'''

# Call Stack
'''def f1():
    print('A')
def f2():
    print('B')
    f1()
def f3():
    f2()
    print('C')
f3()'''

# Call by address(python supports call by address)
'''x=[1,2,3]
def display(y):
    print(id(y))
    y.append(100)
    print(id(y))
print(id(x))
display(x)
print(id(x))
print(x)'''
# Output:[1,2,3]
'''x=[1,2,3]
def display(y):
    y=y+[100]
display(x)
print(x)'''

# Output:[1,2,3,100]
'''x=[1,2,3]
def display(y):
    y+=[100]
display(x)
print(x)'''

# Pipeline
'''def f1():
    return 10
def f2(x):
    return x*10
def f3(x):
    return x*20
res=f3(f2(f1()))
print(res)'''

# Chain of Decorators
'''def upperfun(f):
    def innerfun():
        output=f()
        return output.upper()
    return innerfun
@upperfun
def display():
    s=('we are good students')
    return s
res=display()
print(res)'''

'''def splitstring(fun):
    def innerfun1():
        result=fun()
        return result.split()
    return innerfun1
def upper(f):
    def innerfun2():
        output=f()
        return output.upper()
    return innerfun2
@splitstring
@upper
def display():
    s='we are good students'
    return s
result=display()
print(result)'''

'''items={
    'apple':100,
    'banana':200,
    'orange':300}
def discountpercentage(pct):
    def discountamount(fun):
        def innerfun(x):
            amt=fun(x)
            return amt-amt*(pct/100)
        return innerfun
    return discountamount
@discountpercentage(20)
def getbill(it):
    return sum(it.values())
amount=getbill(items)
print(amount)'''

# Lambda functions
'''def square(n):
    return n**2
res=square(10)
print(res)'''

'''square=lambda n:n**2
res=square(10)
print(res)'''

'''addition=lambda a,b:a+b
res=addition(10,20)
print(res)'''

'''addition =lambda *args:sum(args)
res=addition(10,20,30)
print(res)'''

'''res=(lambda*args:sum(args))(10,20)
print(res)'''

# Squares
'''a=[1,2,3,4,5,6]
b=[i**2 for i in a]
print(b)'''

# Map
'''x=[1,2,3,4,5,6,7]
res=map(lambda n:n**2,x)
print(res)'''

'''x=[1,2,3,4,5,6,7]
res=list(map(lambda n:n**2,x))
print(res)'''

'''x=list(map(int,input().split()))
print(x)'''

# Filter
'''x=[1,2,3,4,5,6,7]
res=list(filter(lambda n:n%2==0,x))
print(res)'''

# Reduce
'''from functools import reduce
x=[1,2,3,4,5,6,7]
res=reduce(lambda a,b:a+b,x)
print(res)'''
















        
    

    




















