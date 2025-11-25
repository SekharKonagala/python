# password is strong or not
'''a=input("Enter a number:")
length=len(a)
if length<6:
    print("Weak")
elif any(char.isdigit()for char in a)and any(char.isupper()for char in a)and any(char.islower()for char in a):
    print("strong")
else:
    print("moderate")'''

# pop vs oop
'''class student:
    institute='vcube'
    def __init__(self,n,a,m1,m2,f):
        self.name=n
        self.age=a
        self.english_marks=m1
        self.maths_marks=m2
        self.fee=f
    def info(self):
        print(self.name,self.age,self.fee)
    def getaverage(self):
        return(self.english_marks+self.maths_marks)/2
    def getgrade(self):
         avg=self.getaverage()
         if avg>70:
             grade="A"
         elif avg>60:
             grade="B"
         else:
             grade="C"
         msg=f'{self.name}has secured{grade}'
         return msg
s1=student('mani',36,45,56,31000)
s2=student('ravi',38,78,67,35000)
s1.info()
s2.info()
res=s1.getgrade()
print(res)
res=s2.getgrade()
print(res)
print(s1.institute)
print(student.institute)
print(s2.name)'''

# given n comma separated numbers and an integers d. write a program to print list which is rotated d times.
# input:1,2,3,4,5
#       2
# output:[3,4,5,1,2]
'''a=input("enter a number:")
d=int(input("enter a number:"))
c=list(map(int,a.split(",")))
d=d%len(c)
r=c[d:]+c[:d]
print(r)
'''

# reverse a string
'''s="hello"
s2=lambda n:n[::-1]
print(s2(s))'''

# 29/5
#frequency of each character
'''s="success"
already_cnt=[]
for ch in s:
    if ch not in already_cnt:
       cnt=s.count(ch)
       print(ch,':',cnt)
       already_cnt.append(ch)'''

#sort a given list of strings in alphabetical order
'''words=["banana","apple","grape","cherry"]
alphabates="abcdef"
res=sorted(words)
print(res)'''


#arrange alphabetical order with hypen(-)is seperated
'''sentence='green-red-yellow-black-white'
words=sentence.split('-')
sort_words=words.sort()
c='-'.join(words)
print(c)'''



# 30/5
#upper case
'''a="this is a test string"
c=a.upper()
print(c)'''

#Bubble sort
'''x=[2,3,16,15,4,5]
cnt=0
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
       if x[i]>x[i+1]:
          x[i],x[i+1]=x[i+1],x[i]
          cnt=cnt+1
print(cnt)
print(x)'''
#upper case
'''s="this is a test string"
c=s.title()
print(c)'''

'''x=[30,'python',50,80,30,'vcube',20,60,'kphb',10]
cnt=0
for j in range(1,len(x)-1):
    for i in range(1,len(x)-1-j):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
            cnt=cnt+1
print(cnt)
print(x)
'''

#sets
'''x={1,2,3}
y=x
y.update(x)
print(x)
print(y)
print(id(x))
print(id(y))
x.add(100)
print(x)
print(y)'''


'''telugu={'p1','p2','p3'}
english={'p4','p3','p5'}
print('only one newspaper everyday',telugu^english)
print('atleast one newspaper everyday',telugu|english)
print('only english newspaper',english-telugu)
print('both newspaper everyday',english&telugu)'''


#title case
'''x=input().split()
for each in x:
    for char in each:
        if char in each:
            print(chr(ord(char)-32)+each[1:],end=' ')
            break'''
    
#bubble sort
'''x=[10,5,15,16,3,2]
cnt=0
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
       if x[i]>x[i+1]:
        x[i],x[i+1]=x[i+1],x[i]
        cnt=cnt+1
print(cnt)
print(x)'''

#built in string methods
'''a=dir(str)
print("Built in string methods in python:")
for methods in a:
    print(methods)'''

'''
#print
      *
     * *
    * * *
n=int(input())
k=n-1
for i in range(1,n+1):
    spaces=" "*k
    stars="* "*i
    print(spaces+stars)
    k=k-1'''

#print even numbers using only one condition
'''n=int(input("Enter a range:"))
for i in range(n):
    if i%2==1:
      print(i+1)'''

# Odd numbers
'''n=int(input("Enter a range:"))
list=[i for i in  range(n) if i%2==1]
print(list)'''







