# Suppression des doublons
elements = input("Entrez des éléments : ").split()
uniques = []

for elem in elements:
    if elem not in uniques:
        uniques.append(elem)

print(f"Éléments uniques : {uniques}")