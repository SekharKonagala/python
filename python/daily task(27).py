'''class A:
    def display(self):
        print('Display from A')
class B:
    def show(self):
        print('Show from B')
    def display(self):
        print('Display from B')
class C(A,B):
    def display(self):
        print('Display from C')
obj=C()
obj.display()
obj.show()
print(C.mro())'''


# To check weather a given number is a neon number or not
'''def neon(n):
    square=n*n
    digit_sum=sum(int(digit)for digit in str(square))
    return digit_sum==n
n=int(input("Enter a number:"))
if neon(n):
    print(f"{n}is a neon number")
else:
    print(f"{n}is not a neon number")'''




# write a python generator function that takes a string as string as input and yields only the alphabetic chcracters.use the generator to print all such characters in order.
# input:"Hi 123 @World!"
# output:H i W o r l d
'''def alpha_chars(text):
    for char in text:
        if char.isalpha():
            yield char
s = "Hi 123 @World!"
print(' '.join(alpha_chars(s)))'''








