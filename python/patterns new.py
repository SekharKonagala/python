# Square Star Pattern
'''n=5
for i in range(n):
    for j in range(n):
        print("* ",end='')
    print()'''

# Right angle triangle
'''
n=5
for i in range(1,n+1):
    print("* "*i)'''

# Inverted right angled triangle
'''n=5
for i in range(n,0,-1):
    print("* "*i)'''

# Pyramid
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)'''

# Inverted pyramid
'''n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"* "*i)'''

# Diamond pattern
'''n=5
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)
for j in range(n,0,-1):
    print(" "*(n-j)+"* "*j)'''

# Number triangle pattern
'''n=5
for i in  range(1,n+1):
    for j in range(1,i+1):
        print(j,end=' ')
    print()'''
# Repeated number pattern
'''n=5
for i in range(1,n+1):
    print((str(i)+" ")*i)'''

# Hallow square pattern
'''n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end='')
        else:
            print("",end=' ')
    print()'''

# Diamond Pattern
# Number Triangle
# Reversed Number Triangle
# Pascal’s Triangle
# Hourglass Pattern
# Alphabet Pattern
# Hollow Square Pattern
