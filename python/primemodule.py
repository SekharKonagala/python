import sys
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
