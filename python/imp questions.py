# 1.you have a list of students marks.how do you remove duplicate marks while keeping the original order?
'''x=[85,65,85,75,45,95,45]
store=[]
store_a=set()
for mark in x:
    if mark not in store_a:
        store.append(mark)
        store_a.add(mark)
print(store)'''


# 2.how can you remove duplicates from a list without using loops
'''marks = [85, 90, 75, 90, 85, 100, 75]
unique_marks = list(dict.fromkeys(marks))
print(unique_marks)'''

'''marks = [85, 90, 75, 90, 85, 100, 75]
unique_marks = sorted(set(marks), key=marks.index)
print(unique_marks)'''

'''import pandas as pd
marks = [85, 90, 75, 90, 85, 100, 75]
unique_marks = pd.Series(marks).drop_duplicates().tolist()
print(unique_marks)'''


# 3.If you have a list of students marks,how would you find the second highest marks without using max()
'''marks = [85, 90, 75, 90, 85, 100, 75]
unique_sorted = sorted(set(marks), reverse=True)
second_highest = unique_sorted[1]
print(second_highest)'''

'''marks = [85, 90, 75, 90, 85, 100, 75]
first = second = float('-inf')
for mark in set(marks):
    if mark > first:
        second = first
        first = mark
    elif first > mark > second:
        second = mark
print(second)'''


# 4.what is the difference between list.copy() and simple assignment(=)?

'''original = [1, 2, 3]
alias = original
alias.append(4)
print(original)  # Output: [1, 2, 3, 4]'''

'''original = [1, 2, 3]
copy = original.copy()
copy.append(4)
print(original)  # Output: [1, 2, 3]'''

'''original = [[1, 2], [3, 4]]
copy = original.copy()
copy[0].append(99)
print(original)  # Output: [[1, 2, 99], [3, 4]]'''











