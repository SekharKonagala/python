a=[1,2,3,4,5]
k=2
k=k%len(a)
for i in range(k):
    last=a.pop()
    a.insert(0,last)
print(a)

