# Affichage avec indice
elements = input("Entrez des mots : ").split()

for index, valeur in enumerate(elements):
    print(f"Indice {index} -> {valeur}")