import os
path=os.getcwd()
print(path)
# for f in os.listdir('D:\\'):
#    print(f)

##os.chdir('C:\\')
##path=os.getcwd()
##print(path)

os.chdir('D:\\')
if os.path.exists('Vcube'):
    print('Directory is exists')
    os.rmdir('Vcube')
else:
    os.mkdir('Vcube')
    print('Directory created')
file_path='D:\\addition.py'
#file_path=os.path.join(os.getcwd(),'addition.py')
fobj=open(file_path,'r')
data=fobj.read()
print(data)
fobj.close()
