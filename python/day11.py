# File1(primemodule.py)

'''import sys
sys.path.append('D:\\')

def isprime(num):
    for d in range(2,(num//2)+1):
        if num%d==0:
            return False
    else:
        return True
def addition(a,b):
    return a+b
if __name__=='__main__':
    res=addition(10,20)
    print(res)

# file2(primemoduleusage1.py)


from primemodule import isprime
n=int(input('enter a number:'))
res=isprime(n)
print(res)'''



# file1(filehandling.py)

fobj=open('D:\\sample3.txt','a')
print(fobj)
if fobj.writable()==True:
    for num in range(2,1001):
        for d in range(2,(num//2)+1):
            if num%d==0:
                break
        else:
            fobj.write(str(num)+'\n')
fobj.close()


# file2(fileread.py)
fobj=open('D:\\sample3.txt','r')
if fobj.readable()==True:
    # data=fobj.read()
    # print(data)
    # data=fobj.readline()
    # print(data)
    # data=fobj.readline()
    # print(data)
    # data=fobj.readlines()
    # print(data)
    fobj.seek(4)
    data=fobj.read(10)
    print(data)
fobj.close()
