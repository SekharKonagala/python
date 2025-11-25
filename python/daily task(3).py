#check all keys and values,print(same)
'''d1={'a':10,'b':20}
d2={'b':20,'a':10,'c':30}
key_list=set(list(d1.keys())+list(d2.keys()))
for k in key_list:
    if k not in d1 or k not in d2 or d1.get(k,0)!=d2.get(k,0):
        print('Not same')
else:
        print('Both are same')'''
#print maximum value in a dictionary without using max()
'''s={'x':10,'y':20,'z':5}
max_key=None
max_value=None
for key in s:
    if max_value is None or s[key]>max_value:
       max_value=s[key]
       max_key=key
print("Key with Maximum value:",max_key)'''

'''s={'x':10,'y':20,'z':5}
c=list(s.keys())
s=c.sort()
print(s)'''

#merge two dictionaries
'''d1={'a':1,'b':2}
d2={'b':3,'c':4}
c={}
for key in d1:
    c[key]=d1[key]
for key in d2:
    c[key]=d2[key]
print(c)'''

#sort a dictionary by its values without using sorted()
'''d={'a':3,'b':1,'c':2}
x=list(d.items())
g={}
for i in range(0,len(d)):
    for j in range(i+1,len(d)):
        if x[i][1]>x[j][1]:
           x[i],x[j]=x[j],x[i]
           s=dict(x)
print(s)'''
           


#max value in dictionary without using max()
'''a={'x':10,'y':20,'z':5}
li=list(a.items())
for i in range(0,len(a)):
    for j in range(i+1,len(a)):
        if li[i][1]>li[j][1]:
           li[i],li[j]=li[j],li[i]
c=li[i][0]
print("Key with maximum value:",c)'''




















