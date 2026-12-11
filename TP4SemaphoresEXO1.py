# on a uen avaribale globale et plusierus 
# thread vellent acceder a la variable globale 
# alors on va verouiller la manipulation de la variable globale 

# les thread von incrementer de 1 la variable globale et lemutex va gere la section critique 

import threading

def main():
    global_counter = 0
    mutex = threading.Lock()

    def incrementation(nom):
        nonlocal global_counter
        mutex.acquire(blocking=True, timeout=-1)
        global_counter += 1
        print(f"valeur du compteur: {global_counter}")
        print(f"Thread {nom}")
        mutex.release()
    
    for i in range(5):
        t1 = threading.Thread(target=incrementation, args=("thread-1",))
        t2 = threading.Thread(target=incrementation, args=("thread-2",))
        t1.start()
        t2.start()
        
    print(f"val: {global_counter}")

if __name__ == "__main__":
    main()
