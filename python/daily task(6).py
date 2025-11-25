# common operations on sets
'''a={1,2,3,4}
b={3,4,5,6}
c=a|b
d=a&b
e=a-b
f=a.symmetric_difference(b)
print(c)
print(d)
print(e)
print(f)'''


# common elements
##a={1,2,3}
##b={2,3,4}
##c={3,4,5}
##d=a&b
##e=b&c
##f=d|e
##print(d)
##print(e)
##print(f)

#find all unique pairs of element whose sum equals to the target value given target is 6
'''x=[1,2,3,4,5,6]
target=6
seen=set()
pairs=set()
for i in x:
    diff=target-i
    if diff in seen:
       pairs.add((min(i,diff),max(i,diff)))
    seen.add(i)
print(list(pairs))'''

     
# write a python program to decode this string by repeating each character according to its count.
# input:encoded='a[2]b[3]c[1]
# output:aabbbc
'''import re
encoded='a[2]b[3]c[1]'
decoded = ""
matches = re.findall(r'([a-zA-Z])\[(\d+)\]', encoded)
for char, count in matches:
   decoded += char * int(count)  
print(decoded)'''



#sort a list of tuples based on the second element of each tuple.
'''x=[('apple',3),('banana',1),('cherry',2)]
for i in range(0,len(x)):
    for j in range(i+1,len(x)):
        if x[i][1]>x[j][1]:
           x[i],x[j]=x[j],x[i]
print(x)'''

# We extract each digit using modulo (%) and integer division (//), skipping zeroes, and rebuild the number without them.?
# Input: Enter number: 1020304050
# output: Value frequencies: 12345
'''number=1020304050
result=''
while number>0:
    digit=number%10
    if digit!=0:
        result=str(digit)+result
    number//=10
print("Value frequencies:",result)'''


#Write a Python program to find the longest increasing contiguous subsequence from a given list of integers.?
# Input: input = [1, 2, 3, 4, 1, 2, 4, 5, 6]
# Output [1, 2, 3, 4]
'''input_list=[1,2,3,4,1,2,4,5,6]
longest = []
current = []
for i in range(len(input_list)):
    if i == 0 or input_list[i] > input_list[i - 1]: 
        current.append(input_list[i])
    else:
        if len(current) > len(longest):  
          longest = current
        current = [input_list[i]]  

if len(current) < len(longest):  
    longest = current

print(longest)'''


# Nested dictionary
'''marks={
    'raju':{'eng':45,'maths':67},
    'siva':{'eng':65,'maths':97},
    'anu':{'eng':85,'maths':97},
    'venkat':{'eng':55,'maths':87},
    'phani':{'eng':35,'maths':27},
    }
highest_math_score = max(marks[k]['maths'] for k in marks)  
students=''
for k in marks:
    if marks[k]['maths'] == highest_math_score:
        students+=k+','
students=students.rstrip(',')
print(students)  '''























