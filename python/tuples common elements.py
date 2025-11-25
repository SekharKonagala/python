##a=(1,2,3,4)
##b=(3,4,5,6)
##result=tuple(set(a).intersection(set(b)))        
##print(result)

'''a=(5,2,9,1)
b=(3,6,8,4)
c=list(a)
d=list(b)
e=c+d
e.sort()
f=tuple(e)
print(f)'''


##a=(1,2,3,4)
##b=(3,4,5,6)
##c=list(a)
##d=list(b)
##e=c+d
##e.sort()
##f=tuple(e)
##print(f)

'''x=[5,4,6,3,7,2,8,1,9]
cnt=0
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
       if x[i]>x[i+1]:
          x[i],x[i+1]=x[i+1],x[i]
          cnt=cnt+1
print(cnt)
print(x)'''


##a=(5,2,9,1)
##b=(3,6,8,4)
##c=a+b
##d=sorted(c)
##print(tuple(d))

