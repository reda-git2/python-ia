# garder les nombres pairs

# initialisation

nombres = [4, 7, 10, 13, 22, 5, 8]
nombres_pairs = []

# 1re méthode boucle

for nombre in nombres:
    if nombre % 2 == 0:
        nombres_pairs.append(nombre)

# 2ème méthode compréhension de liste

nombres_pairs_v2 = [nombre for nombre in nombres if nombre % 2 == 0]

# affichage

print("voici la liste par défaut:", nombres)
print("voici la liste avec les nombres pairs méthode boucle:", nombres_pairs)
print("voici la liste avec les nombres pairs compréhension de liste:", nombres_pairs_v2)