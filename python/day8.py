# DAY8 - 27&30

# Multi level inheritence
  # Bottom up apporach
  # describe -> Human,Employee,Manager

'''class Human:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
class Employee(Human):
    def __init__(self,name,age,empno,salary):
        super().__init__(name,age)
        self.empno=empno
        self.salary=salary
    def info(self):
        super().info()
        print(self.empno,self.salary)
class Manager(Employee):
    def __init__(self,name,age,empno,salary,rights):
        super().__init__(name,age,empno,salary)
        self.rights=rights
    def info(self):
        super().info()
        print(self.rights)
obj=Human('raju',36)
obj.info()
obj=Employee('raju',36,1,50000)
obj.info()

obj=Manager('raju',36,1,50000,'special')
obj.info()'''

# Multiple inheritence
'''class A:
    def display(self):
        print('Display from A')
class B:
    def show(self):
        print('Show from B')
class c(A,B):
    def display(self):
        print('Display from C')
obj=c()
obj.display()
obj.show()
print(c.mro())'''

# Example
'''class calc1:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def addition(self):
        return self.a+self.b
class calc2:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def mul(self):
        return self.x*self.y
class calculator(calc1,calc2):
    def __init__(self,d,e):
        calc1.__init__(self,d,e)
        calc2.__init__(self,d,e)
obj=calculator(10,20)
res=obj.addition()
print(res)
res=obj.mul()
print(res)'''

# Magic methods
# Variables & Objects are same

#ADD
'''a=10
b=20
c=a.__add__(b) # c=a+b
print(c)'''

'''a='raju'
b='krishna'
c=a.__add__(b) # c=a+b
print(c)'''

# append
'''x=[10,20,'vcube']
x.append(100)
res=isinstance(x,list)
print(res)'''

# Polimarphism
# 2types of polimarphism in java(static/complier,dynamic/runtime).
# python supports only dynamic/runtime polimarphism.
'''import random
class cat:
    def sounds(self):
        print('Miyam Miyam')
class dog:
    def sounds(self):
        print('BOW BOW')
class rat:
    def sounds(self):
        print('Keech Keech')
c=cat()
d=dog()
r=rat()
list_objs=[c,d,r]
random.shuffle(list_objs)
for obj in list_objs:
    obj.sounds()'''

'''import random
class cat:
    def sounds(self):
        print('Miyam Miyam')
class dog:
    def sounds(self):
        print('BOW BOW')
class rat:
    def sounds(self):
        print('Keech Keech')
def callmethod(obj):
    obj.sounds()
c=cat()
d=dog()
r=rat()
callmethod(c)#d&r in c also'''

# Inheritance
'''class A:
    def display(self):
        print('Display from A')
    def show(self):
        print('Show from A')
class B(A):
    def display(self):
        print('Dispaly from B')
obj=B()
obj.display()
obj.show()
print(dir(B))
print(B.mro())'''












        














