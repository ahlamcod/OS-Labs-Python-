import threading
import os
import getpass
import time

def f1():
    x=1
    pid = os.getpid()          # PID du processus principal
    print(f"PID = {pid} , X={x} ")
    time.sleep(1)          # pour montrer le parallélisme

def f2():
    x=2
    pid = os.getpid()          # PID du processus principal
    print(f"PID = {pid} , X={x} ")
    time.sleep(1)          # pour montrer le parallélisme
        
# Création des 2 threads
th1 = threading.Thread(target=f1)
th2 = threading.Thread(target=f2)

# Lancement des 2 threads
th1.start()
th2.start()

# Attendre la fin des 2 threads
th1.join()
th2.join()

