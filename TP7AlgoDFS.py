import networkx as nx
import matplotlib.pyplot as plt


# ===============================
# Création et dessin du graphe
# ===============================
def creer_et_dessiner_graphe():
    G = nx.DiGraph()  # graphe orienté

    # 1️⃣ Nombre de nœuds
    n = int(input("Donnez le nombre de nœuds : "))

    print("Entrez les noms des nœuds :")
    noeuds = []
    for i in range(n):
        nom = input(f"  Nœud {i+1} : ")
        noeuds.append(nom)
        G.add_node(nom)

    # 2️⃣ Nombre de liens
    m = int(input("Donnez le nombre de liens (arcs) : "))

    print("Entrez les liens sous la forme : source destination")
    for i in range(m):
        src = input(f"  Arc {i+1} - source : ")
        dst = input(f"  Arc {i+1} - destination : ")
        G.add_edge(src, dst)

    # 3️⃣ Dessin du graphe
    plt.figure(figsize=(14, 10))

    pos = nx.spring_layout(
        G,
        seed=42,
        k=1.5,
        iterations=100
    )

    nx.draw_networkx_nodes(
        G,
        pos,
        node_color="#AED6F1",
        node_size=2500,
        edgecolors="black"
    )

    nx.draw_networkx_labels(
        G,
        pos,
        font_size=10,
        font_weight="bold"
    )

    nx.draw_networkx_edges(
        G,
        pos,
        arrowstyle="->",
        arrowsize=25,
        width=1.8,
        connectionstyle="arc3,rad=0.1"
    )

    plt.title("Graphe orienté des dépendances", fontsize=14)
    plt.axis("off")
    plt.show()

    return G


# ===============================
# DFS pour détecter l’interblocage
# ===============================
def dfs_interblocage(G):
    L = []                     # pile
    arcs_marques = set()
    arcs_barres = set()
    tour = 1

    print("\n--- Début DFS ---")

    for n in G.nodes():
        if n not in L:
            print(f"\n Départ depuis le nœud {n}")
            L.append(n)
            courant = n

            while L:
                print(f"\n--- Tour {tour} ---")
                afficher_pile(L)
                tour += 1

                arcs_sortants = [
                    (courant, v)
                    for v in G.successors(courant)
                    if (courant, v) not in arcs_marques
                    and (courant, v) not in arcs_barres
                ]

                if arcs_sortants:
                    arc = arcs_sortants[0]
                    dest = arc[1]

                    print(f"Exploration de l'arc {arc}")
                    arcs_marques.add(arc)

                    # Détection de cycle
                    if dest in L:
                        print("\n❌ Interblocage détecté !")
                        print(f"Arc {arc} mène vers {dest} déjà dans la pile")
                        afficher_pile(L)
                        return L

                    L.append(dest)
                    courant = dest

                else:
                    print(f"Aucun arc sortant depuis {courant} → retour arrière")
                    L.pop()

                    for u in G.predecessors(courant):
                        arcs_barres.add((u, courant))

                    if L:
                        courant = L[-1]

    print("\n✅ Pas d'interblocage détecté")
    return L


# ===============================
# Affichage de la pile
# ===============================
def afficher_pile(L):
    if not L:
        print("Pile : (vide)")
    else:
        print("Pile : " + " | ".join(L))


# ===============================
# Menu principal
# ===============================
def menu():
    G = None
    pile_courante = []

    print("==============================================")
    print(" Bienvenue au Détecteur d’interblocage par DFS ")
    print("==============================================")

    while True:
        print("\nMenu :")
        print("1. Créer et dessiner un graphe orienté")
        print("2. Appliquer DFS et détecter l’interblocage")
        print("3. Voir l’état de la pile")
        print("4. Quitter")

        choix = input("Votre choix : ")

        match choix:
            case "1":
                G = creer_et_dessiner_graphe()
                pile_courante = []

            case "2":
                if G is None:
                    print("\n⚠️ Veuillez d’abord créer un graphe.")
                else:
                    pile_courante = dfs_interblocage(G)

            case "3":
                print("\nÉtat actuel de la pile :")
                afficher_pile(pile_courante)

            case "4":
                print("\nAu revoir 👋")
                break

            case _:
                print("\n❌ Choix invalide. Réessayez.")


# ===============================
# Programme principal
# ===============================
menu()
