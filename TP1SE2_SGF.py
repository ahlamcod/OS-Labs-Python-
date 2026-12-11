# a Création et écriture
f= open("fichier.txt", "w") #en mode écriture pour créer
f.write("Bonjour le monde.\n")
f.write("Python programmation.\n")
f.write("Gestion de fichier.\n")
f.close()

#b Lecture et totale de fichier 
f = open("fichier.txt", "r")
contenu= f.read()
print(contenu)
f.close()

#c Lecture ligne par ligne et l'ajout d'un num de ligne
f = open("fichier.txt", "r")
i=1
for ligne in f:
        print(f"Ligne {i}: {ligne.strip()}") #chercher fait quoi
        i += 1
f.close()

#d Ajouter du contenue à la fin du fichier
f = open("fichier.txt", "a")
f.write("TP en Python.\n")
f.write("Traveaux pratiques sur les fichiers.\n")
f.close()

#e compter le nombre de lignes et de mots ma solution
f = open("fichier.txt", "r")
i= 0
s=0 
for ligne in f:
      i += 1
      s += 1
      for char in ligne:
             if char==" ":
                    s+=1
print(f"Nombre de lignes est: {i} et le nombre de mots est: {s}")
f.close()

#e compter le nombre de lignes et de mots solution 2
f = open("fichier.txt", "r")
i= 0
s=0 
for ligne in f:
      i += 1
      m = ligne.split()
      s= s+ len(m)
print(f"Nombre de lignes est: {i} et le nombre de mots est: {s}")
f.close()
# solution du prof
f = open("fichier.txt", "r")
lines= f.readlines()
num_lines= len (lines)
num_words= sum(len(line.split()) for line in lines)
print(f"Nombre de lignes est: {num_lines} et le nombre de mots est: {num_words}")
f.close()

#f rechercher un mot dans un fichier:
mot= input()
f = open("fichier.txt", "r")
lines= f.readlines()
test= False
for i, line in enumerate(lines, start=1):
       if mot in line:
                 test = True
                 print(f"mot trouvé à la ligne {i}: {line.strip()}")
if not test:
       print("mot non trouvé")
f.close()

#h copie de fichier.txt nommé copy_fichier.txt
f = open("fichier.txt", "r")
lacopy= f.read()
f.close()
f_copy= open("copy_fichier.txt", "w")
f_copy.write(lacopy)
f_copy.close()

#print(lines)
#f.close()

    #writ() read() exists() remove()
    #fichier = open("data.txt", "r") pour lire
    # fichier.close() pour fermeture

