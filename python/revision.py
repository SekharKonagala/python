x=[10,20,150,167,45,3,4,89,200,90,78,100]
'''
out=max(x)
print(out)
'''

for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
        
print(x)
