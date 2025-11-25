##x=[(5,7),(6,-2),(-1,4),(2,0)]
##x.append(100)
##print(x)

#sort a tuple inside a list
'''x=[(5,7),(6,-2),(-1,4),(2,0)]
for i in range(0,len(x)):
    for j in range(i+1,len(x)):
        if x[i][0]>x[j][0]:
           x[i],x[j]=x[j],x[i]
print(x)'''

##x={'a':10,'b':20,'c':30}
##res=x.popitem()
##print(res)
##print(x)

'''x={'a':10,'b':20,'c':30}
y=x.copy()
print(x)
print(y)
print(id(x))
print(id(y))'''

##x={'a':10,'b':20,'c':30}
##y={}
##y.update(x)
##print(x)
##print(y)
##print(id(x))
##print(id(y))

'''x={'a':10,'b':20,'c':30}
y=(x)
print(x)
print(y)
print(id(x))
print(id(y))'''

#nested list into a single list
##a=[[1,2],[3,4],[5,6]]
##b=[]
##for sub_list in a:
##    b.extend(sub_list)
##print(b)


#find & return all tuples from a given list of tuples divisible by 6
'''x=[(6,24,12),(60,12,6),(12,18,21)]
x2=[]
for each in x:
    cnt=0
    for item in each:
        if item%6==0 :
            cnt+=1
            if cnt==3:
                x2.append(each)
                break
print(x2)'''

#symmetric difference between two sets
##a={1,2,3,4}
##b={3,4,5,6}
##output=a.symmetric_difference(b)
##print(output)

