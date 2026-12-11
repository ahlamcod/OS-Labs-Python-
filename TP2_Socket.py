#processus serveur

#partie connexion
import socket

hote= ""
port= 12800
conexion_principale= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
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

#il faut avoir la partie client
import socket 
hote= 12800
connexion_avec_serveur= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
connexion_avec_serveur.connect((hote, port))
print("Connexion établit avec le serveur sur le port {}".format(port))
()
msg_a_envoyer= "hello"
while msg_a_envoyer != b"fin":
    msg_a_envoyer = input(">")
    #Lpeut planter si vous tapez des caractères spéciaux
    msg_a_envoyer = msg_a_envoyer.encode()
    #On envoie le message
    connexion_avec_serveur.send(msg_a_envoyer)
    msg_recu= connexion_avec_serveur.recv(1024)
    print(msg_recu.decode()) #Là encore, peut planter s'il y a des accents

print("Fermeture de la connexion")
connexion_avec_serveur.close()

