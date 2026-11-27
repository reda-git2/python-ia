# compter les voyelles d'une phrase

# initialisation

phrase = input("quelle est votre phrase: ")
voyelles = "aeiouy"
compteur = 0

# parcours de la boucle pour compter le nombre de voyelles

for lettre in phrase:
    if lettre.lower() in voyelles:
        compteur += 1

# affiche du nombre de voyelles 
print("le nombre de voyelles dans", phrase, "est de:", compteur) 