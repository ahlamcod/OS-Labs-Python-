#les bibliothèques
from threading import Thread
from threading import Lock

# création des ressources
r1= Lock()
r2= Lock()

#fonctions des thread
def F1():
    r1.acquire(blocking=True, timeout=- 1)
    print("Zone risquée f1.1")
    r2.acquire(blocking=True, timeout=- 1)
    print("Zone risquée f1.2")
    r1.release()
    r2.release()

def F2():
    r2.acquire(blocking=True, timeout=- 1)
    print("Zone risquée f2.1")
    r1.acquire(blocking=True, timeout=- 1)
    print("Zone risquée f2.2")
    r1.release()
    r2.release()


#création des thread et actions des thread
t1= Thread(target=F1)
t2= Thread(target=F2)

t1.start()
t2.start()
t1.join()
t2.join()


#remarque il ya 3 sénario possible 2 sans interblocage et un avec l'interblocage et sa dépend du scheduler
"""# ===============================
# Bibliothèques utilisées
# ===============================
# Thread : permet de créer des threads (exécution concurrente)
# Lock   : permet de créer un mutex pour protéger une ressource
from threading import Thread, Lock


# ===============================
# Création des ressources partagées
# ===============================
# r1 et r2 représentent deux ressources critiques
# Chaque ressource est protégée par un verrou (mutex)
r1 = Lock()
r2 = Lock()

# ===============================
# Fonction exécutée par le thread 1
# ===============================
def F1():
    # Le thread F1 demande d'abord la ressource r1
    r1.acquire(blocking=True, timeout=-1)
    print("Zone risquée f1.1 (r1 verrouillée)")

    # Ensuite, il demande la ressource r2
    r2.acquire(blocking=True, timeout=-1)
    print("Zone risquée f1.2 (r2 verrouillée)")

    # Libération des ressources après utilisation
    r1.release()
    r2.release()


# ===============================
# Fonction exécutée par le thread 2
# ===============================
def F2():
    # Le thread F2 demande d'abord la ressource r2
    r2.acquire(blocking=True, timeout=-1)
    print("Zone risquée f2.1 (r2 verrouillée)")

    # Ensuite, il demande la ressource r1
    r1.acquire(blocking=True, timeout=-1)
    print("Zone risquée f2.2 (r1 verrouillée)")

    # Libération des ressources après utilisation
    r1.release()
    r2.release()


# ===============================
# Création des threads
# ===============================
# Chaque thread exécute une fonction différente
t1 = Thread(target=F1)
t2 = Thread(target=F2)


# ===============================
# Démarrage des threads
# ===============================
# Les threads s’exécutent en concurrence
t1.start()
t2.start()


# ===============================
# Synchronisation
# ===============================
# Le programme principal attend la fin des threads
t1.join()
t2.join()


# ===============================
# Remarque importante
# ===============================
# Il existe 3 scénarios possibles :
# 1) F1 termine avant F2 → pas d’interblocage
# 2) F2 termine avant F1 → pas d’interblocage
# 3) F1 verrouille r1 et F2 verrouille r2,
#    chacun attend l’autre → interblocage
# Le résultat dépend du scheduler du système
"""
