# DAY2 - 10&11

# Nested dictionary
'''marks={
     'raju':{'eng':45,'maths':98},
     'siva':{'eng':55,'maths':97},
     'gopi':{'eng':65,'maths':92},
     'ravi':{'eng':75,'maths':91},
    }
result=marks['raju']['maths']# find normal
print(result)
result=list(marks.keys())[0]# find through the keys
print(result)
# find highest marks
first=list(marks.keys())[0]
for k in marks:
    if marks[first]['maths']<marks[k]['maths']: # marks[first]['eng']<marks[k]['eng']
        first=k
print(first)'''

# Scripting
'''print('we are good students')
print('practice dailt')
print('python is easily language')
print('mostly used language')'''

# Pop
'''def f1():
    print('we are good students')
    print('practice daily')
def f2():
    print('python is easily language')
    print('mostly used language')
f1()
f2()
f1()'''

# Prime logic
'''def isprime(num):
    for d in range(2,(num//2)+1):
        if num%d==0:
            return False # print(False)
           # break
    else:
        return True # print(True)
def main(): # main function
    n=int(input('Enter a number:'))
    res=isprime(n)
    print(res)

    for i in range(1,101): # 1 to 100 prime numbers
        if isprime(i)==True:
            print(i)
main()'''

# Amstrong number
'''def digitcount(num):
    d_cnt=0
    while num>0:
        num=num//10
        d_cnt=d_cnt+1
    return d_cnt
def isamstrong(num):
    bkp=num
    s=0
    d_cnt=digitcount(num)
    while num>0:
        t=num%10
        s=s+t**d_cnt
        num=num//10
    if s==bkp:
        return True
    else:
        return False
result=isamstrong(156)
print(result)
# digit count
cnt=digitcount(44567898765)
print(cnt)'''

# Types of parameters
'''def addition(a,b):
    c=a+b
    return c
result=addition(10,20)
print(result)'''

# 1.Positional parameters
'''def addition(a,b):
    c=a+b
    return c
result=addition(10)# missed one value
print(result)'''

# 2.Default argument
# default parameters should be at last
'''def addition(a,b=20): #(a=30,b):
    c=a+b
    return c
result=addition(10)
print(result)'''

# 3.keyword arguments
'''def info(name,age):
    s=f''My friend name is {name} and his/her age is {age}.''
    return s
res=info(age=36,name='raju') # 'raju',36 is also given but order is important.
print(res)'''
    
# 4.list of arguments(used in N no.of inputs are taken at that time we used).
'''def addition(a,b):
    c=a+b
    print(c)
res=addition(10,20)
print(res)'''

'''def addition(*args):
    print(args)
res=addition(10,20,30,'raju', True,'siva')# given in a tuple.
print(res)'''

'''def addition(*args):
    s=0
    st=''
    for i in args:
        if type(i)==int:
            s=s+i
        if type(i)==str:
            st=st+i
    return s,st
res=addition(10,20,30,40,50,'rama','siva')
print(res)'''

# 5.Dictionary of keywords arguments.
'''def dispaly(**kwargs):
    print(kwargs)
dispaly(name='raju',age=36,gender='Male')'''

# All type of parameters are used
'''def display(a,b,*args,s='',**kwargs): # order is important(1.position 2.list 3.default 4.dictionary)
    print('Mandatory inputs')
    print(a,b,sep=s)
    if len(args)>0:
        print('list of arguments received')
        print(args)
    if len(kwargs)>0:
        print('dictionary of keyword arguments received')
        print(kwargs)
display('raju','sivaram',10,20,s='-',name='ram',age=36)'''

# Generator
   # Normal
'''def evennumbers(start,end):
    for i in range(start,end+1):
        if i%2==0:
            return i
res=evennumbers(1,10)
print(res)'''

'''def evennumbers(start,end):
    output=[]
    for i in range(start,end+1):
        if i%2==0:
            output.append(i)
    return output
           
res=evennumbers(1,100)
print(res)'''

# using return
'''def genexp():
    print('first value')
    return 10
    print('second value')
    return 20
    print('third value')
    return 30
result=genexp()
print(result)'''

# using yeild (output:gives object)
'''def genexp():
    print('first value')
    yield 10
    print('second value')
    yield 20
    print('third value')
    yield 30
res=genexp()
print(res)'''

'''def genexp():
    print('first value')
    yield 10
    print('second value')
    yield 20
    print('thire value')
    yield 30
for i in genexp():
    print('Inside loop')
    print(i)'''

# even numbers using yield
'''def evennumbers(s,e):
    for i in range(s,e+1):
        if i%2==0:
            yield i
for j in evennumbers(1,100):
    print(j)'''

# Scope
'''x=10
def display():
    print(x)
display()
print(x)'''

'''x=10 # global variable
def display():
    y=20 # local variable
    print(x)
    print(y)
display()
print(x)'''

# output:30,20,10
'''x=10# global
def display():
    y=20 # local
    x=30 # local(first priority gives local variable)
    print(x)
    print(y)
display()
print(x)'''

# output:30,20,30
'''x=10 #(x=30 because change the global value to 30)
def display():
    global x #change x to global
    y=20
    x=30
    print(x)
    print(y)
display()
print(x)'''

# non local
'''def outerfun():
    print('sekhar')
    def innerfun():
        print('chanti')
outerfun()'''

'''def outerfun():
    print('sekhar')
    def innerfun():
        print('chanti')
    innerfun() # it is a local(call inside the function.)
outerfun()'''

# non local
'''def outerfun():
    print('sekhar')
    x=10 #local
    def innerfun():
        print('chanti')
        print(x) # non local
    innerfun()
    print(x)
outerfun()'''

'''def outerfun():
    print('sekhar')
    x=10
    def innerfun():
        nonlocal x
        print('chanti')
        x=20
        print(x)
    innerfun()
    print(x)
outerfun()'''

'''def outerfun():
    print('sekhar')
    def innerfun():
        print('chanti')
    return innerfun
fun=outerfun()
print(fun)
fun()'''

'''def outerfun():
    print('sekhar')
    def innerfun():
        print('chanti')
        return 10
    return innerfun
fun=outerfun()
print(fun)
fun()'''

'''def outerfun():
    print('sekhar')
    def innerfun():
        print('chanti')
        return 5
    return innerfun() #{innerfun()(print:sekhar,chanti,5,error)},{innerfun(print:sekhar,object,chanti)}
fun=outerfun()
print(fun)
fun()'''

'''def outerfun():
    x=10
    def innerfun():
        print(x)
    return innerfun
fun=outerfun() # memory ->x,innerfun ->innerfun -memory destroy
fun()'''


# output:3
'''x=10
def divide(y):
    z=y//x
    return z
res=divide(30)
print(res)'''
    
# output:error
'''x=10
def divide(y):
    z=y//x
    return z
def modify():
    global x
    x=0
modify()
res=divide(30)
print(res)'''

# closures
'''def outerfun():
    x=10
    def innerfun():
        return x
    return innerfun
fun=outerfun()
def divide(y):
    z=y//fun()
    return z
res=divide(30)
print(res)'''

# Higher order functions
'''def display():
    print('vcube')
def show(fun):
    print('python')
    fun()
show(display)'''

# Decorator
'''def decfun(fun):
    def innerfun():
        print("*"*20)
        fun()
        print("*"*20)
    return innerfun
@decfun
def display():
    print('We are good students')
@decfun
def show():
    print('Practicing daily')
display()
show()'''

























