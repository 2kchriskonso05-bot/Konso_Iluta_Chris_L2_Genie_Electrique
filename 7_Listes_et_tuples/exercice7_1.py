# Tri à bulles manuel
nombres = [int(x) for x in input("Entrez des nombres : ").split()]
n = len(nombres)

for i in range(n):
    for j in range(0, n - i - 1):
        if nombres[j] > nombres[j + 1]:
            nombres[j], nombres[j + 1] = nombres[j + 1], nombres[j]

print(f"Liste triée : {nombres}")