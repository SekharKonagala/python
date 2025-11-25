'''import time
x=0
def increament(y):
    global x
    local_x=x
    local_x=local_x+y
    time.sleep(1)
    x=local_x
increament(10)
increament(20)
print(x)  
'''


'''import time
import threading
x=0
def increament(y,lck):
    global x
    lck.acquire()
    local_x=x
    local_x=local_x+y
    time.sleep(1)
    x=local_x
    lck.release()
lck=threading.Lock()
t1=threading.Thread(target=increament,args=(10,lck))
t2=threading.Thread(target=increament,args=(20,lck))
t1.start()
t2.start()
t1.join()
t2.join()
print(x)'''




