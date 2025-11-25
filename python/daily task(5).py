# 1. Write a Python program to merge all the dictionaries in the list into a single dictionary.?
# Input: [{'a': 1}, {'b': 2}, {'c': 3}]
# Output: {'a': 1, 'b': 2, 'c': 3}

'''a=[{'a': 1}, {'b': 2}, {'c': 3}]
b={}
for ch in a:
    b.update(ch)
print(b)'''

# 2. Write a Python program to count how many times each value appears in the dictionary.?
#Input: my_dict = {
#   'a': 1,
#   'c': 1,
#   'd': 3,
#   'e': 2,
#  'f': 1}     
#output: Value frequencies: {1: 3, 2: 1, 3: 1}

'''my_dict={'a':1,
         'c':1,
         'd':3,
         'e':2,
         'f':1
         }   
a={}
for value in my_dict.values():
    a[value]=a.get(value,0)+1
print("Value frequencies:",a)'''

#3. Write a Python program to flatten all elements from the structure into a single list of values.?
# Input: nested_list = nested = [{1, 3},2, [4, 5], (6, 7),8]
# Output: [1,3,2,4,5,6,7,8]

'''a=[{1,3},2,[4,5],(6,7),8]
b=[]
for item in a:
   if isinstance(item,(list,tuple,set)):
      b.extend(item)
   else:
       b.append(item)
print(b)
'''

                                                                                                   
