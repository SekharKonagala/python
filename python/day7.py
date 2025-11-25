# DAY7 - 25&26

# Access modifiers
# Public
#Private(self.__marks)
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks # self.__marks=marks
    def info(self):
        print(self.name,self.marks)# self.__marks
    def getsign(self):
        if self.marks>70: # self.__marks
            print('Happily Signed')
        else:
            print('We will discuss in your school ground')
s1=student('raju',45)
s1.marks=85 # s1.__marks=85
s1.info()
s1.getsign()'''

# Get run set run
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks 
    def info(self):
        print(self.name,self.__marks)
    def getsign(self):
        if self.__marks>70: 
            print('Happily Signed')
        else:
            print('We will discuss in your school ground')
    def getmarks(self):
        return self.__marks
    def setmarks(self,m1):
        if m1>0 and m1<100:
            self.__marks=m1
s1=student('raju',45)
s1.setmarks(85)
s1.info()
s1.getsign()
m=s1.getmarks()
print(m)'''


# Inheritance
'''class calc:
    def __init__(self,p,t,r):
        self.principle=p
        self.tenure=t
        self.roi=r
    def simpleint(self):
        amt=(self.principle*self.tenure*self.roi)//100
        msg=f'amount including intrest is { amt} '
        return msg
obj=calc(100000,12,10)
res=obj.simpleint()
print(res)'''

'''class calc:
    def __init__(self,p,t,r):
        self.principle=p
        self.tenure=t
        self.roi=r
    def simpleint(self):
        amt=(self.principle*self.tenure*self.roi)//100
        msg=f'amount including intrest is { amt} '
        return msg
class newcalc(calc):
    pass
obj=newcalc(100000,12,10)
res=obj.simpleint()
print(res)'''

'''class A: # Base/super/parent
    def display(self):
        print('We are good students')
class B(A): # Sub/derived/child
    def show(self):
        print('Practicing daily')
obj=B()
obj.display()
obj.show()'''

# Method overriding
# Changing the behaviour of the base class method in the child class is called method overriding 
'''class A:
    institute = 'Vcube'
    def __init__(self,a,b):
        print('Constructor from A')# Base/super/parent
        self.x=a
        self.y=b
    def display(self):
        print('We are good students')
class B(A): # Sub/derived/child
    def __init__(self,d,e):
        print('Constructor from B')
        super().__init__(d,e)
    def show(self):
        print('Practicing daily')
        print(self.x,self.y)
    def display(self):
        print('We are good students sometimes')
        super().display()
obj=B(10,20)
obj.display()
obj.show()
B.institute='Scube'
print(obj.institute)
print(A.institute)
print(B.institute)'''

# Single inheritance

# file1 : bankcalc.py
class Bank:
    def __init__(self,p,t,r):
        self.principle=p
        self.tenure=t
        self.roi=r
    def simpleint(self):
        return (self.principle*self.tenure*self.roi)/100
    @classmethod
    def generateobj(cls,info):
        p,t,r=info.split('|')
        obj=cls(int(p),int(t),int(r))
        return obj
# file2 : newbankcalc.py
from bankcalc import Bank
class NewBank(Bank):
    def compoundint(self):
        amt=(1+self.principle)*self.tenure**(self.roi/100)
        return amt
# file3 : simpleintres.py

from newbankcalc import NewBank
obj=NewBank.generateobj('100000|12|10')
amount=obj.simpleint()
print('Amount including intrest is ',amount)
amount=obj.compoundint()
print('Amount including intrest is ',amount)























