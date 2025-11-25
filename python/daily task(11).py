# strong number
''' num=int(input("Enter a number:"))
while num>0:
    t=num%10
    print(t)
    while t>1:
        print(t)
        t=t-1
    num=num//10'''

# Write a Python function to find the minimum and maximum elements in a list without using built-in functions like min() or max().?
# Input: numbers = [10, 25, 3, 45, 1, 100]
# Output:  Minimum: 1
#          Maximum: 100

# using min,max
'''value=[10,25,3,45,1,100]
max_value=max(value)
min_value=min(value)
print(min_value)
print(max_value)'''

'''def find_max_min(numbers):
    min_value = numbers[0]
    max_value = numbers[0]

    for num in numbers:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num

    return min_value, max_value
value = [10, 25, 3, 45, 1, 100]
min_value, max_value = find_max_min(value)

print("Minimum value:", min_value)
print("Maximum value:", max_value)'''

# without using min,max

'''def find_extremes(numbers):
    smallest = numbers[0]  # Start with the first number
    largest = numbers[0]    # Start with the first number

    for num in numbers:
        if num < smallest:  # If a number is smaller than the current smallest, update it
            smallest = num
        if num > largest:   # If a number is greater than the current largest, update it
            largest = num

    return smallest, largest

# Example usage

values = [10, 25, 3, 45, 1, 100]
minimum, maximum = find_extremes(values)

print("minimum value:",minimum)
print("maximum value:", maximum)'''

# Write a Python function that takes a number as a parameter and returns the sum of its digits.?
# Input:145644
# Output:24
'''def sum(n):
    s=0
    for i in str(n):
        s=s+int(i)
    return s
res=sum(145644)
print(res)'''

# Write a function to check whether a number is a strong number or not
'''def isstrong(num):
    bkp=num
    s=0
    while num>0:
        t=num%10
        f=1
        while t>0:
            f=f*t
            t=t-1
        s=s+f
        num=num//10
    if bkp==s:
        return'strong'
    else:
        return'not strong'
a=int(input("Enter a number:"))
res=isstrong(a)
print(res)'''
     












































            
    
































