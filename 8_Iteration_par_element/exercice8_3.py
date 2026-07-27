# Parcourir une matrice (tableau 2D)
matrice = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for ligne in matrice:
    for val in ligne:
        print(val, end="\t")
    print()