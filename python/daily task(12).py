# 1. Write a function to count frequency of each word in a sentence.?
#            Input: "apple banana apple"
#            Output{'apple': 2, 'banana': 1}
'''def word_frequency(sentence):
    words = sentence.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq
s="apple banana apple"
result=word_frequency(s)
print(result)'''


# 2. Write a function to count vowels in a given string.?
#       Input: "Hello World"
#       Output: 3

'''s="Hello world"
vowels='aeiouAEIOU'
vowel_count=sum([1 for char in s if char in vowels])
print("vowel count:",vowel_count)'''

# Using functions
'''def vowel_count(s):
    vowels='aeiouAEIOU'
    return sum([1 for char in s if char in vowels])
s="Hello world"
count=vowel_count(s)
print("vowel count:",count)'''


# 3. Write a function to return the sum of all even numbers in a list.?
#    Input: [1, 2, 3, 4, 5, 6]
#    Output: 12
     
'''def sum_even_numbers(numbers):
    return sum(num for num in numbers if num%2==0)
a=[1,2,3,4,5,6]
result=sum_even_numbers(a)
print(result)'''


