# febonacii series using recursive
'''def febonacii(pos):
    if pos<=1:
        return pos
    return febonacii(pos-1)+febonacii(pos-2)
for i in range(0,11):
    res=febonacii(i)
    print(res)'''

'''x=[10,20,'vcube',True,'python']
it=iter(x)
print(it)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)
res=next(it)
print(res)'''

# iterators
'''x=[i for i in range(1,11)]
it=iter(x)
for i in it:
    print(i)
    if i==5:
        break
print('*'*20)
for i in it:
    print(i)'''

# enumerate
'''x=[10,20,'vcube',True,'python']
for i in enumerate(x,start=5):
    print(i)'''



# Write a recursive function to calculate factorial of a number.?
#       Input: 5
#       Output: 120
'''def factorial(n):
    if n==1:
        return n
    return n*factorial(n-1)
res=factorial(5)
print(res)'''





# Write a recursive function in Python to calculate the sum of the digits of a given  integer n.?
#        Input: 1234
#        Output:  Sum of digits of 1234 is: 10     
'''def sum_of_digits(sum):
    if sum==0:
        return 0
    else:
        return (sum%10)+sum_of_digits(sum//10)
           
res=sum_of_digits(157)
print(res)'''
            

























