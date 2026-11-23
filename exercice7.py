# retirer les doublons en gardant l'ordre

# initialisation

nombres = [3, 1, 3, 2, 1, 5, 2]
sans_doublons = []


# boucle qui parcourt la liste

for nombre in nombres:
    if nombre not in sans_doublons:
        sans_doublons.append(nombre)             

# affichage des listes

print("voici la liste par défaut:", nombres)
print("voici la liste sans doublons:", sans_doublons)

# code ancienne version
# compteur = 0
# for nombre2 in sans_doublons:
 #       if nombre == nombre2:
  #          compteur += 1
   # if compteur == 0:
    #    sans_doublons.append(nombre)
    # compteur = 0  