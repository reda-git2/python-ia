# écrire une fonction moyenne(notes) qui reçoit une liste de notes et renvoie leur moyenne. Si la liste est vide, elle renvoie None
 

# définition de la fonction
def moyenne(notes):
    somme = 0
    if len(notes) == 0:
        return None
    for note in notes:
        somme += note
    return somme / len(notes)


# test de la fonction
print(moyenne([12, 15, 18]))   # 15.0
print(moyenne([10]))           # 10.0
print(moyenne([]))             # None                