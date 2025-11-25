# 1.Find the Students Names and Subjects who are get Zero in any subject?
#Input: D= {'RAJU': {'Eng': 0, 'Phy': 90, 'Math': 46}, 
#                   'PINKY': {'Phy': 45, 'Eng': 65, 'Math': 0}, 
#                   'SITA': {'Math': 46, 'Eng': 50, 'Phy': 45}, 
#                   'MAHESH': {'Eng': 0, 'Phy': 19, 'Math': 99}}

#Output:  { ‘RAJU’:’ENG’, ‘PINKY’:’MATH’,’MAHESH’:’ENG’}xc

'''D= {'RAJU': {'Eng': 0, 'Phy': 90, 'Math': 46}, 
                  'PINKY': {'Phy': 45, 'Eng': 65, 'Math': 0}, 
                   'SITA': {'Math': 46, 'Eng': 50, 'Phy': 45}, 
                   'MAHESH': {'Eng': 0, 'Phy': 19, 'Math': 99}}
output={}
for k,v in D.items():
    for k1,v1 in v.items():
        if v1==0:
            output[k]=k1
print(output)'''

# 3. Write a function that checks whether a number is even or odd.?
'''def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
num = int(input("Enter a number: "))
print(f"The number {num} is {check_even_odd(num)}.")'''
#same
'''def evenodd(num):
    if num%2==0:
        return"Even"
    else:
        return"Odd"
num = int(input("Enter a number: "))
res=evenodd(num)
print(res)'''

#1 to 100 even numbers
'''def even_numbers():
    for num in range(1,101):
        if num%2==0:
            print(num,end=" ")
even_numbers()'''

# 2. Map each word to a set of its unique characters.?
#  Input:  ["hello", "world"]
#  output: { 'hello': {'h', 'e', 'l', 'o'}, 'world': {'w', 'o', 'r', 'l', 'd'} }
'''words = ["hello", "world"]
result = {word: set(word) for word in words}
print(result)'''


# How many times will x be incremented
##x=0
##for i in range(4):
##    for j in range(i):
##        x+=1
##        print(x)












