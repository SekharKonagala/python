# Binary search
'''x=[1,2,3,4,5,7,12,9,10]
x.sort()
ele=12
def binaryserch(x,ele,s,e):
    middle=(s+e)//2
    if s>e:
        return False
    elif x[middle]==ele:
        return True
    elif x[middle]<ele:
        return binaryserch(x,ele,middle+1,e)
    elif x[middle]>ele:
        return binaryserch(x,ele,s,middle-1)
    else:
        pass
s=binaryserch(x,ele,0,len(x)-1)
print(s)'''


# OTP
'''import random
otp=random.randint(100000,999999)
print("Your OTP is:",otp)
entered_otp=int(input("Enter the OTP:"))
if entered_otp==otp:
    print("OTP verfied successfully!")
else:
    print("Invalid OTP.please try again.")'''
                      
            
