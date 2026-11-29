# exercice 10 : le palindrome.

# initialisation

mot = input("Quel est votre mot: ")
mot = mot.lower()
mot_renverser = ""

# construction du mot inversé

for i in range(len(mot) - 1, -1, -1):
    mot_renverser += mot[i]

# # comparaison et affichage

if mot_renverser == mot:
    print(mot, "est un palindrome")
else:
    print(mot, "n'est pas un palindrome")