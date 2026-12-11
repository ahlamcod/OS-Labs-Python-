from time import sleep
from threading import Lock
mutex= Lock()
compteur = 0 #variable globale
limite= 100
def calcul():
    global compteur
    for c in range(limite):
        temps= compteur
        #simule un
        sleep(0.000000001)
        # Le thread demande la ressource  compteur
        mutex.acquire(blocking=True, timeout=-1)
        print("Zone risquée (compteur verrouillée)")
        compteur= temps + 1
        # Libération des ressources après utilisation
        mutex.release()
        print(f"Final counter value: {compteur}")
        
compteur= 0
calcul()
from threading import Thread

compteur= 0
for i in range(4):
     p= Thread(target= calcul)
     p.start() # Les threads s’exécutent en concurrence
     p.join() # Le programme principal attend la fin de thread



# Remarque importante
# ===============================
# Il existe 3 scénarios possibles :
# 1) F1 termine avant F2 → pas d’interblocage
# 2) F2 termine avant F1 → pas d’interblocage
# 3) F1 verrouille r1 et F2 verrouille r2,
#    chacun attend l’autre → interblocage
# Le résultat dépend du scheduler du système
