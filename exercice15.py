#écrire une fonction qui calcule le nombre de points d'une équipe de foot à partir de ses victoires et de ses matchs nuls :


# définition fonction qui compte le nombre de points
def calcul_point(victoire, nul, points_victoire=3):
    return victoire * points_victoire + nul


# test
print(calcul_point(10, 4))       # 34  → 10 × 3 + 4 × 1
print(calcul_point(10, 4, 2))    # 24  → 10 × 2 + 4 × 1
print(calcul_point(0, 0))        # 0
print(calcul_point(10, 4, 3))    # 34
print(calcul_point(10, 4, 4))    # 44