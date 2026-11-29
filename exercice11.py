# à partir d'un texte, compter combien de fois chaque mot apparaît.

# initialisation

texte = "le chat et le chien et le lapin"
repetitions = {}

# comptage de chaque mot

for mot in texte.split():

    if mot not in repetitions:
        repetitions[mot] = 1
    else:
        repetitions[mot] += 1

# boucle qui affiche le mot et son nombre de répétitions

for mot, nb_repetitions in repetitions.items():
    print(mot, ":", nb_repetitions)