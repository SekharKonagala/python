# SORT AND FIND MINIMUM AND MAXIMUM

'''x=[2,8,6,9,5,3]
for j in range(0,len(x)-1):
    for i in range(0,len(x)-1-j):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
print(x)
minimum=x[0]
maximum=x[-1]
print("minimum:",minimum)
print("maximum:",maximum)'''

'''x=[2,8,6,9,5,3]
for i in range(len(x)):
    min_idx=i
    for j in range(i+1,len(x)):
        if x[j]<x[min_idx]:
            min_idx=j
    x[i],x[min_idx]=x[min_idx],x[i]
print("sorted list:",x)
minimum=x[0]
maximum=x[-1]
print("minimum:",minimum)
print("maximum:",maximum)'''

# CHECK PRIME NUMBERS
'''x = [1, [2, 3, [4, 5, 6], 7]]
output = []

for item in x:
    if type(item)==list:
        for subitem in item:
            if type(subitem)==list:
                for val in subitem:
                    output.append(val)
            else:
                output.append(subitem)
    else:
        output.append(item)
prime_numbers=[]
for num in output:
    if num<2:
        continue
    is_prime=True
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            continue
        is_prime=False
        break
    if is_prime:
        prime_numbers.append(num)
print("prime numbers:",prime_numbers)'''


