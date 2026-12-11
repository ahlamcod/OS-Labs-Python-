#processus serveur

#partie connexion
import socket

hote= ""
port= 12800
conexion_principale= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
conexion_principale.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) #i add it 
conexion_principale.bind((hote, port))
conexion_principale.listen(5)
print("Le serveur écoute à présent sur le port {}".format(port))

connexion_avec_client, infos_connexion= conexion_principale.accept()

#partie traitement
msg_recu = b""
while msg_recu != b"fin":
    msg_recu = connexion_avec_client.recv(1024)
    #L'instruction ci-dessous peut lever une exception si le message
    #Réceptionné comporte des accents
    print(msg_recu.decode())
    connexion_avec_client.send(b"5 / 5")

print("Fermeture de la connexion")
connexion_avec_client.close()
conexion_principale.close()

