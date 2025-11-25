n=int(input('enter a number:'))
while n<=200:
    if n<=50 and n>=0:
        print('low range')
        break
    elif n<=100 and n>=50:
        print('medium range')
        break
    elif n<=200 and n>=100:
        print('high range')
        break
