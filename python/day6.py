# DAY6 - 23&24

class student:
    institute='Vcube'
    std_fees=[]
    def __init__(self,n,a,m1,m2,f):
        self.name=n
        self.age=a
        self.english_marks=m1
        self.maths_marks=m2
        self.fee=f
        student.std_fees.append(f)
    def info(self):
        print(self.name,self.age,self.fee)
    def getaverage(self):
        return (self.english_marks+self.maths_marks)/2
    def getgrade(self):
        avg=self.getaverage()
        if avg>70:
            grade='A'
        elif avg>60:
            grade='B'
        else:
            grade='C'
        msg=f'{self.name} has secured {grade } grade'
        return msg
    @classmethod
    def getrevenue(cls):
        amt=sum(cls.std_fees)
        msg=f'{cls.institute} has generated {amt} revenue'
        return msg
    @classmethod
    def generateobj(cls,std):
        n,a,m1,m2,f=std.split('|')
        obj=cls(n,int(a),int(m1),int(m2),int(f))
        return obj
    @staticmethod
    def isweekday(day):
        if day>=1 and day<=5:
            return True
        else:
            return False
        
'''s1=students('raju',36,45,98,35000)
s2=students('siva',37,54,33,53000)
s1.info()
s2.info()
res=s1.getgrade()
print(res)
res=s2.getgrade()
print(res)
print(s1.institute)
print(students.institute)
print(s1.std_fee)
res=students.getrevenue() # res=s1.getrevenue()
print(res)'''

students=[
          'raju|36|45|56|31000',
          'siva|37|67|78|34000',
          'anu|33|89|98|30000',
          'raju|36|45|56|31000',
          'siva|37|67|78|34000',
          'anu|33|89|98|30000',
          'raju|36|45|56|31000',
          'siva|37|67|78|34000',
          'anu|33|89|98|30000',
          ]
student_objs=[]
for s in students:
    obj=student.generateobj(s)
    student_objs.append(obj)

for obj in student_objs:
    obj.info()
    msg=obj.getgrade()
    print(msg)

res=student.isweekday(2)
print(res)

# Prime logic
'''class primenumber:
    def __init__(self,n):
        self.num=n
    def isprime(self):
        for d in range(2,(self.num//2)+1):
            if self.num%d==0:
                return False
        else:
            return True
obj=primenumber(11)
res=obj.isprime()
print(res)'''
