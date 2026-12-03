# fichier qui contient mes fonctions


# définition d'une fonction qui compte les mots d'une phrase/texte
def compter_mots(texte):
    repetitions = {}
    for mot in texte.split():
        if mot not in repetitions:
            repetitions[mot] = 1
        else:
            repetitions[mot] += 1
    return repetitions     


# définition d'une fonction qui affiche le comptage ligne par ligne
def afficher_comptage(repetitions):
    for mot, nb_repetitions in repetitions.items():
        print(mot, ":", nb_repetitions)