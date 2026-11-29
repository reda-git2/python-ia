# à partir d'un dictionnaire joueur → buts, afficher les trois meilleurs buteurs, du meilleur au moins bon.

# initialisation

buts = {"Lukaku": 12, "Doku": 7, "De Bruyne": 9, "Trossard": 5, "Openda": 10}
podium = {}
maximum = -1
ordre = 0

# ajout des 3 meilleurs buteurs

for i in range(3):
    for joueur in buts:
        if joueur not in podium:
            if maximum < buts[joueur]:
                maximum = buts[joueur]
                meilleur_joueur = joueur
    podium[meilleur_joueur] = maximum
    maximum = -1

# affichage du podium

for joueur, nb_buts in podium.items():
    ordre += 1
    print(str(ordre) + ".",joueur, ":", nb_buts)