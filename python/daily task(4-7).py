'''p=int(input('Enter a principle:'))
t=int(input('Enter a tenure:'))
r=int(input('Enter a roi:'))

amt=p*t*r//100
print('Amount including simple intrest is',amt)'''



class NegativeValueError(Exception):
    def __init__(self,msg):
        self.message=msg
    def insertmsg(self):
        print('self.message')
        print('Inserting this message into DB.')
    try:
        p=int(input('Enter a principle:'))
        t=int(input('Enter a tenure:'))
        r=int(input('Enter a roi:'))
        if p<0 or t<0 or r<0:
            raise NegativeValueError('Negative values are not allowed.')
        amt=p*t*r//100
        print('Amount including simple intrest is',amt)
    except NegativeValueError as e:
        e.insertmsg()
        
