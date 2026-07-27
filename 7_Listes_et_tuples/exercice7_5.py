# Inversion sans fonction intégrée
items = input("Entrez des mots : ").split()
inverse = []

for i in range(len(items) - 1, -1, -1):
    inverse.append(items[i])

print(f"Liste inversée : {inverse}")