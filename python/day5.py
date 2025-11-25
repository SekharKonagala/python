# DAY5 - 19&20

# febonacii series using recursive function.
'''def febonacii(pos):
    if pos<=1:
        return pos
    return febonacii(pos-2)+febonacii(pos-1)
for i in range(0,11):
    res=febonacii(i)
    print(res,end=' ')'''


# What Is Memoization?
# - It’s a form of caching where function results are saved based on their input arguments.
# - Especially useful in recursive algorithms or dynamic programming, where the same subproblems are solved repeatedly.

'''feb_series={}
def fib(n):
    if n in fib_series:
        return fib_series[n],feb_series
    if n<=1:
        result=n
    else:
        result=fib(n-1)[0]+fib(n-2)[0]
    feb_series[n]= result
    return result,feb_series'''

# Iterators
'''x=[10,20,'vcube',True,'python']
for i in x:
    print(i)'''

'''x=[10,20,'vcube',True,'python']
x={10:'a',20:'b','vcube':'c',True:'d','python':'e'}
it=iter(x)
print(it)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)'''

# using normal[output:(1,2,3,4,5)(1,2,3,4,5,6,7,8,9,10)]
'''x=[i for i in range(1,11)]
for i in x:
    print(i)
    if i==5:
        break
print("*"*10)
for i in x:
    print(i)'''

# using iterator[output:(1,2,3,4,5)(6,7,8,9,10)]
'''x=[i for i in range(1,11)]
it=iter(x)
for i in it:
    print(i)
    if i==5:
        break
print("*"*10)
for i in it:
    print(i)'''

# Enumerate
'''x=[10,20,'vcube',True,'python']
for i in enumerate(x,start=5):
    print(i)'''

'''x={10,20,'vcube',True,'python'}
for i in enumerate(x,start=5):
    print(i)'''

'''x={10,20,'vcube',True,'python'}
for k,v in enumerate(x):
    print(k,v)'''


# OOPS

# Scripting
'''print('we are good students')
print('practicing daily')
print('python is easiest to learn')
print('And powerfull aswell')'''

# POP
'''def f1():
    print('we are good students')
    print('practicing daily')
def f2():
    print('python is easiest to learn')
    print('And powerfull aswell')
f1()
f2()
f1()'''
    
# OOPS
'''class First:
    def f1(self):
        print('we are good students')
        print('practicing daily')
    def f2(self):
        print('python is easiest to learn')
        print('And powerfull aswell')
obj1=First()
obj2=First()
obj1.f1()
obj1.f2()
obj2.f1()'''


# Addition of two numbers
'''class calculator():
    def __init__(self,a,b):
        self.x=a
        self.y=b
    def addition(self):
        return self.x+self.y
    def mul(self):
        return self.x*self.y
obj1=calculator(10,20)
obj2=calculator(100,200)
res=obj1.addition()
print(res)
res=obj2.addition()
print(res)
res=obj1.mul()
print(res)
res=obj2.mul()
print(res)'''













        
