# garder les nombres pairs

# initialisation

nombres = [4, 7, 10, 13, 22, 5, 8]
nombres_pairs = []

# parcours de la boucle

for nombre in nombres:
    if nombre % 2 == 0:
        nombres_pairs.append(nombre)

# 2ème methode

nombres_pairs_v2 = [nombre for nombre in nombres if nombre % 2 == 0]


# affichage

print("voici la liste par défaut:", nombres)
print("voici la liste avec les nombres pairs:", nombres_pairs)
print("voici la liste avec les nombres pairs:", nombres_pairs_v2)