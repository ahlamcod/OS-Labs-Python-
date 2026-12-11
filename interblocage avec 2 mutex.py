from threading import Thread, Lock

r1 = Lock()
r2 = Lock()

def F1():
    r1.acquire()
    r2.acquire()
    r1.release()
    r2.release()

def F2():
    r2.acquire()
    r1.acquire()
    r1.release()
    r2.release()

t1 = Thread(target=F1)
t2 = Thread(target=F2)
t1.start()
t2.start()
t1.join()
t2.join()
