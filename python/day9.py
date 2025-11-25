# DAY9 - 1&2

# Duck Type/Polymarphism both are same

# Operator Overloading

'''class Quantity:
    def __init__(self,qty):
        self.qty=qty
    def info(self):
        print(self.qty)
    def __add__(self,other):
        obj=Quantity(self.qty+other.qty)
        return obj
    def __gt__(self,other):
        if self.qty>other.qty:
            return True
        else:
            return False
q1=Quantity(10)
q2=Quantity(20)
q3=q1+q2
q1.info()
q2.info()
q3.info()
print(q2>q1)'''

'''class students:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def info(self):
        print(self.name,self.age,self.marks)
    def __eq__(self,other):
        if self.name==other.name and self.age==other.age and self.marks==other. marks:
            return True
        else:
            return False
    def __str__(self):
        return self.name+'-'+str(self.age)+'-'+str(self.marks)
    def __repr__(self):
        return self.name
s1=students('raju',36,67)
s2=students('raju',36,67) # s2=students('siva',45,76)
print(s1==s2)
print(s1)
print(s2)# print(s2)
print([s1,s2])'''


# Abstraction

# FILE 1
# PARENTCLASS
'''from abc import ABC,abstractmethod
class Calculator(ABC):
    def __init__(self,num):
        self.num=num
    @abstractmethod
    def isprime(self):
        pass
    @abstractmethod
    def isperfect(self):
        pass
    def info(self):
        print('It is implemented in parent class')


# FILE 2
# CHILDCLASS
from parentclass import Calculator
class MainCalc(Calculator):
    def isprime(self):
        for d in range(2,(self.num//2)+1):
            if self.num%d==0:
                return False
            else:
                return True
    def isperfect(self):
        s=0
        for d in range(1,(self.num//2)+1):
            if self.num%d==0:
                s=s+d
        if s==self.num:
            return True
        else:
            return False
# FILE 3
# ABSTRACTION
from childclass import MainCalc
obj=MainCalc(6)
res=obj.isprime()
print(res)
res=obj.isperfect()
print(res)
obj.info()'''

# PROPERTY DECORATOR
# FILE 1
'''class student:
    """
         This is the class to deal with student data
    """
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks
    def info(self):
        """
           info method is use to print student details
        """
        print(self.name,self.__marks)

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,m):
        self.__marks=m

s1=student('raju7',45)
s1.marks=85
print(s1.marks)
s1.info()'''

# FILE 2
'''from day9 import student
help(student)'''










