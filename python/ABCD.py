# 1 to 100 EVEN numbers
'''i=1
while i<=100:
    if i%2==0:
        print(i)
    i=i+1'''

# 1 to 100 ODD numbers
'''i=1
while i<=100:
    if i%2!=0:
        print(i)
    i=i+1'''

# Alternate Prime numbers
'''num=2
cnt=0
while num<=1000:
    d=2
    while d<=num//2:
        if num%d==0:
            break
        d=d+1
    else:
       if cnt%2==0:
          print(num)
       cnt+=1
    num=num+1'''
        
# Add,Sub,Mul,Div.
'''while True:
    a=int(input('enter a number:'))
    b=int(input('enter second number:'))
    print('1.addition','2.subtraction','3.multipication','4.division',)
    ch=int(input('choose the option:'))
    if ch==1:
        p=a+b
        print(p)
    elif ch==2:
        q=a-b
        print(q)
    elif ch==3:
        r=a*b
        print(r)
    elif ch==4:
        s=a/b
        print(s)
    else:
        print(Another)'''

# Append
'''x=[10,20,30,40,50,60]
x.append(1)
print(x)'''

# ATM Sum
'''amount=4000
while True:
    print('1.deposite','2.withdraw','3.check balance')
    ch=int(input('choose the option:'))
    if ch==1:
        a=int(input('enter how much amount should be deposite:'))
        amount=amount+a
        print(amount)
    elif ch==2:
        b=int(input('enter withdraw amount:'))
        amount=amount-b
        print(amount)
        if amount<b:
            print(amount)
    elif ch==3:
        print(amount)
    elif ch==4:
        print(amount)
        break'''



# Binary Search
'''x=[1,2,3,4,5,6,7,8,9]
ele=int(input('enter element to search:'))
cnt=0
for i in x:
    cnt=cnt+1
    if i==ele:
      print(True)
    break
else:
    print(False)
print(cnt)'''


# Bubble Sort
'''x=[10,5,15,16,3,2]
cnt=0
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
         if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
            cnt=cnt+1
print(cnt)
print(x)'''


#rotations
'''input1=[1,2,3,4,5]
n=int(input('Enter the number of rotation:'))
ch=input('choose rotation you want(lr/rr):')
if ch=='lr':
    output=input1[n:]+input1[:n]
    print(output)
elif ch=='rr':
    output=input1[-n:]+input1[:-n]
    print(output)'''

#find even and odd
'''x=[1,2,3,4,5,6,7,8,9,10,145]
output1=[i for i in range(1,len(x)) if i%2==0]
print(output1)
output2=[i for i in range(1,len(x)) if i%2!=0]
print(output2)'''

# Command
'''command=input().split()
print(command)'''

# Count Even Numbers
'''x=[2,7,4,9,6,11]
count=0
for i in x:
    if i % 2==0:
        print(i,end=" ")'''












