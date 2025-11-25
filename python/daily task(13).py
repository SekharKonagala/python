# 1. create a decorator should change all lowercase to uppercase letters and all uppercase letters to lowercase in the string
# Input:Hello Python 123
# Output:hELLO pYTHON 123
'''def swap_case(fun):
    def innerfun1():
        output=fun()
        return output.swapcase()
    return innerfun1
@swap_case
def display():
    s="Hello Python 123"
    return s
result=display()
print(result)'''

#Without using swapcase
'''def swap_case(fun):
    def innerfun1():
        output = fun()  # Call the function
        swapped_output = "".join(
            chr(ord(c) + 32) if "A" <= c <= "Z" else chr(ord(c) - 32) if "a" <= c <= "z" else c
            for c in output
        )  # Swap manually
        return swapped_output
    return innerfun1

@swap_case
def display():
    return "Hello Python 123"

result = display()
print(result)'''

# 2. Find all substrings of a string
'''def substring(s):
    substrings=[]
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            substrings.append(s[i:j])
    return substrings
string="abc"
result=substring(string)
print(result)'''

# 3. Write a Python decorator that removes all spaces from the string returned by a function..?
#            Input: "Hi welcome to vcube"
#          Output:"Hiwelcometovcube"
'''def remove_spaces(func):
    def wrapper():
        output = func()  # Call the function
        return output.replace(" ", "")  # Remove all spaces
    return wrapper

@remove_spaces
def display():
    return "Hi welcome to vcube"

result = display()
print(result)'''

# 4. Write a decorator to remove non-alphabet characters from the string.?
#       Input: "H3ll0, W@rld!"
#       Output: HllWrld
'''import re
def remove_non_alpha(func):
    def wrapper():
        output = func()  # Call the function
        return re.sub(r'[^a-zA-Z]', '', output)  # Remove non-alphabet characters
    return wrapper
@remove_non_alpha
def display():
    return "H3ll0, W@rld!"
result = display()
print(result)'''

# 5. write a python function that takes a list of strings and returns the longest common prefix among them.if there is no common prefix,return an empty string"".
# input:["flower","flow","flight"]
# output:"fl"

'''def longest_common_prefix(strs):
    if not strs:
        return ""

    prefix = strs[0]  
    
    for s in strs[1:]:  
        while not s.startswith(prefix): 
            prefix = prefix[:-1] 
            if not prefix:
                return ""  
    return prefix
words = ["flower", "flow", "flight"]
result = longest_common_prefix(words)
print(result)
'''

# input:6            
#      23
# output:6,12,18
'''a=int(input())
b=int(input())
s=[]
for i in range(a,b):
    if i%6==0:
        s.append(str(i))
if not s:
    print("No items found")
else:
    print(" ".join(s))'''


# create a python decorator @capitalize_words that capitalizes the first letter or every word in the string returned by the original function,
# input:"hello from python decorator example",
# output:"Hello From Python Decorator Example"
'''def capitalize_words(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return " ".join(word.capitalize() for word in result.split()) if isinstance(result, str) else result
    return wrapper

@capitalize_words
def sample_text():
    return "hello from python decorator example"

print(sample_text()) '''

# write a python program to count the frequency of each character in a string using dictionary comprehension.
# input:"mississippi"
# output:{'p':2,'i':4,'s':4,'m':1}

'''def char_frequency(string):
    return {char: string.count(char) for char in set(string)}

input_string = "mississippi"
output = char_frequency(input_string)
print(output)  '''


# Create a python decorator @timer that measures and prints the execution time of a function.

'''import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time: {end_time - start_time:.6f} seconds")
        return result
    return wrapper
@timer
def example_function():
    time.sleep(2)  # Simulating a delay
    return "Completed!"

print(example_function())  '''

# 3. Write a Python generator function that yields all non-empty substrings of a given string s. A substring is a contiguous sequence of characters within the string.?
 # Input: "abc"
# Output: ['a', 'ab', 'abc', 'b', 'bc', 'c']

'''def substring(s):
    substring=[]
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
             substring.append(s[i:j])
    return substring
string="abc"
result=substring(string)
print(result)'''












































