# écrire une fonction qui reçoit un nombre et renvoie True s'il est premier, False sinon.


# définition de la fonction 
def est_premier(nombre):
    if nombre < 2:
        return False
    for i in range(2, nombre):
        if nombre % i == 0:
            return False
    return True


# test
print(est_premier(0)) # False
print(est_premier(1)) # False
print(est_premier(2)) # True
print(est_premier(3)) # True
print(est_premier(9)) # False
print(est_premier(13)) # True
print(est_premier(97)) # True
print(est_premier(150)) # False