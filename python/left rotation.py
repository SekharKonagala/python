'''a=[1,2,3,4,5]
n=int(input('Enter the number of rotation :'))
ch=input('choose rotation you want (lr/rr):')
if ch=='lr':
    output=a[n:]+a[:n]
    print(output)
elif ch=='rr':
    output=a[-n:]+a[:-n]
    print(output)'''
a=[1,2,3,4,5]
k=2
k=k%len(a)
for i in range(k):
    last=a.pop()
    a.insert(0,last)
print(a)
