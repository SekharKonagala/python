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
