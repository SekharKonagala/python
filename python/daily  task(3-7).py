
# Exceptin Handling
# Try,Except,Finally
try:
    num=int(input('Enter a numerator:'))
    den=int(input('Enter a denaminator:'))
    res=num//den
except zerodivisionerror:
    print('denomenator should not zero')
except valueerror:
    print('value should be integer')
except exception:
    print('something went wrong')
else:
    print('there is no exception')
    print('division result is',res)
    
finally:
    print('mandatory statements')
print('program complete successfully')
    
    
