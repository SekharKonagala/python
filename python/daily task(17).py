# 1.A function that receives a string s and returns the longest contiguous substring of s that is a palindrome. 
# Input: s = "abaxyzzyxf"
# Output: "xyzzyx"
'''def is_palindrome(s):
    return s==s[::-1]
def longest_palindrome(s):
    longest=""
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            substr=s[i:j]
            if is_palindrome(substr) and len(substr)>len(longest):
                longest=substr
    return longest
s="abaxyzzyxf"
res=longest_palindrome(s)
print(res)'''

# 2.write a python program to check given password is strong password or not ?  using decorator
# Input:Vcube@123
# Output:True

'''def strong(fun):
    def innerfun1():
        password=fun()
        upper=lower=digit=spl_char=False
        if len(password)<9: 
            return 'Not a strong password'
        for char in password:
           if char.isupper():
               upper=True
           if char.islower():
                lower=True
           if char.isdigit():
               digit=True
           if char in "@#$%^&+=":
                spl_char = True

        if upper and lower and digit and spl_char:
            return 'strong password'
        else:
            return'Not a strong password'
    return innerfun1
@strong
def display():
    return  input("Enter a password:")
result=display()
print(result)'''

#Example
'''import re

def password_strength(func):
    def innerfun():
        password = func()
        pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@#$%^&+=]).{8,}$"
        return bool(re.match(pattern, password))  
    return innerfun

@password_strength
def get_password():
    return "Vcube@123"  
print(get_password())'''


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

# 4. Write a Python function called reverse_dictionary that takes a dictionary as input, where values may be repeated, and returns a new dictionary where each value becomes a key and maps to a list of all keys in the original dictionary that had that value.
# Input: {'a': 1, 'b': 2, 'c': 1}
# output={1:['a', 'c'], 2: ['b']}

''' def reverse_dictionary(original_dict):
    reversed_dict = {}
    for key, value in original_dict.items():
        if value not in reversed_dict:
            reversed_dict[value] = [key]
        else:
            reversed_dict[value].append(key)
    return reversed_dict
input_dict = {'a': 1, 'b': 2, 'c': 1}
output = reverse_dictionary(input_dict)
print(output)''' 

# 5) Write a Python function that takes a list of strings as input and returns the longest common prefix shared among all the strings. If there is no common prefix, return an empty string.
# Input: ["flower", "flow", "flight"]
# Output: "fl"

'''def common_prefix(a):
    if not a:
        return None
    prefix=a[0]
    for s in a[1:]:
        while not s.startswith(prefix):
            prefix=prefix[:-1]
            if not prefix:
                return None
    return prefix
words=["flower", "flow", "flight"]
result=common_prefix(words)
print(result)'''

# 6) Write a Python function  that takes a string s as input and returns a dictionary. The dictionary should map each unique character in the string to a list of all the indices where that character appears.
# Input: “banana”
# Output={'b':[0], 'a': [1,3,5], 'n': [2,4]}
'''def character(s):
    output={}
    for i,char in enumerate(s):
        if char in output:
            output[char].append(i)
        else:
            output[char]=[i]
    return output
s="banana"
print(character(s))'''



























