def input_system_parameters():
    #Demande à l'utilisateur le nombres des processus pi et nombre de ressources ri:
    nb_processes = int(input("Entrez le nombre de processus : "))
    nb_resources = int(input("Entrez le nombre de types de ressources : "))
    resources_instances = [] #Liste des instances des ressources
    for i in range(nb_resources):
        instances = int(input(f"Entrez le nombre des instances pour la ressource R{i+1} : "))
        resources_instances.append(instances)

    return nb_processes, nb_resources, resources_instances


def create_matrix(nb_processes, nb_resources, matrix_name):
#Crée une matrice (allocation ou requêtes)
    
    print(f"\nCréation de la matrice {matrix_name} :")
    matrix = []

    for i in range(nb_processes):
        row = []
        print(f"Processus P{i+1} :")
        for j in range(nb_resources):
            value = int(input(f"  Ressource R{j+1} : "))
            row.append(value)
        matrix.append(row)
    return matrix

#l'algorithme du banquier pour détecter un interblocage.
def bankers_algorithm(allocation, request, available):
    nb_processes = len(allocation)
    nb_resources = len(available)
    # Calcul de la matrice Need = Request - Allocation
    need = []
    for i in range(nb_processes):
        row = []
        for j in range(nb_resources):
            row.append(request[i][j] - allocation[i][j])
        need.append(row)
    # Copie des ressources disponibles
    A = available[:]
    # Liste des processus terminés
    finish = [False] * nb_processes
    safe_sequence = []
    while len(safe_sequence) < nb_processes:
        found = False
        for i in range(nb_processes):
            if not finish[i]:
                # Vérifier si Need[i] <= A
                can_execute = True
                for j in range(nb_resources):
                    if need[i][j] > A[j]:
                        can_execute = False
                        break
                if can_execute:
                    # Le processus peut s'exécuter
                    for j in range(nb_resources):
                        A[j] += allocation[i][j]
                    finish[i] = True
                    safe_sequence.append(f"P{i}")
                    found = True
        if not found:
            # Aucun processus ne peut avancer
            print("\n Interblocage détecté : état non sûr")
            return False
    print("\n État sûr détecté")
    print("Séquence sûre :", " -> ".join(safe_sequence))
    return True


def main():
    nb_processes, nb_resources, resources_instances = input_system_parameters()
    allocation_matrix = create_matrix(nb_processes, nb_resources, "Allocation")
    request_matrix = create_matrix(nb_processes, nb_resources, "Requêtes")

    # Affichage pour vérification
    print("\n--- Affichage ---")
    print("Nombre de processus :", nb_processes)
    print("Nombre de ressources :", nb_resources)
    print("Instances des ressources :", resources_instances)

    print("\nMatrice d'allocation :")
    for row in allocation_matrix:
        print(row)

    print("\nMatrice de requêtes :")
    for row in request_matrix:
        print(row)

    # Calcul des ressources disponibles
    available = resources_instances[:]

    for j in range(nb_resources):
        for i in range(nb_processes):
            available[j] -= allocation_matrix[i][j]

    print("\nRessources disponibles :", available)

    # Appel de l'algorithme du banquier
    bankers_algorithm(allocation_matrix, request_matrix, available)


if __name__ == "__main__":
    main()
