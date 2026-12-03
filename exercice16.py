# reprendre ton exercice 11 (compter les mots) et le transformer en fonction réutilisable, rangée dans un fichier séparé, puis l'importer dans un autre fichier pour l'utiliser.
from outils_texte import compter_mots, afficher_comptage

# test de la fonction compter_mots et afficher_comptage
textes = ["le chat et le chien et le lapin", 
    "un deux un trois deux un", 
    "il était une fois un chat qui comptait jusqu'à un deux trois deux un",]
for texte in textes:
    repetitions = compter_mots(texte)
    afficher_comptage(repetitions)
    print("---")