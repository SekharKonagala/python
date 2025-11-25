# DAY10 - 3&4

# Recurssion
'''def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
res=factorial(5)
print(res)'''

# custom/userdefine exception
'''p=int(input('Enter principle:'))
t=int(input('Enter tenure:'))
r=int(input('Enter roi:'))
if p<0 or t<0 or r<0:
    raise ValueError('Negative values are not allowed')
amt=p*t*r//100
print('Amount including simple intrest is ',amt)'''

'''class negativevalueserror(Exception):
    def __init__(self,msg):
        self.message=msg
    def insertmsg(self):
        print(self.message)
        print('Inserting the message into DB')
try:
    p=int(input('Enter principle:'))
    t=int(input('Enter tenure:'))
    r=int(input('Enter roi:'))
    if p<0 or t<0 or r<0:
        raise negativevalueserror('Negative values are not allowed')
    amt=p*t*r//100
    print('Amount including simple intrest is ',amt)
except negativevalueserror as e:
    e.insertmsg()'''

'''x=[1,2,3,4]
def display(y):
    y=y+[100]
display(x)
print(x)'''

'''x=[1,2,3,4]
def display(y):
    y+=[100]
display(x)
print(x)'''


# MONKEY PATCHING
'''class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def addition(self):
        return self.a+self.b+self.c
def add(self):
    return self.a+self.b+self.c
calculator.addition=add
obj1=calculator(10,20)
obj2=calculator(100,200)
obj1.c=30
res=obj1.addition()
print(res)
print(obj1.c)'''

'''import time
def changesleep(second):
    print(f'{second} sleep is skipped')
time.sleep=changesleep
def display():
    print('Display started')
    time.sleep(5)
    print('Display ended')
display()'''

# DESTRUCTOR
'''class student:
    def __init__(self,name,marks):
        print('Constructor called')
        self.name=name
        self.marks=marks
    def info(self):
        print(self.name,self.marks)
    def __del__(self):
        print('Destructor called')
def generateobj():
    obj1=student('raju',87)
    obj1.info()
generateobj()'''

# RUNTIME ERROR(ex:10/0)
'''num=int(input('Enter numeratorL:'))
den=int(input('Enter denomenator:'))
res=num//den
print('Division result is ',res)
print('Program successfully completed')'''

'''try:
    num=int(input('Enter numerator:'))
    den=int(input('Enter denomenator:'))
    res=num//den
    # print(a)
except ZeroDivisionError:
    print('Denominator should not zero')
except ValueError:
    print('input should be integers')
except exception:
    print('Something went wrong')
else:
    print('There is no exception')
    print('Division result is ',res)
finally:
    print('Mandatory statements')
print('program successfully completed')'''



    



