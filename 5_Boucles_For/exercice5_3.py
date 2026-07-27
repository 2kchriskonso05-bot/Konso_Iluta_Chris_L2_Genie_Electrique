# Inverser une chaîne avec boucle
texte = input("Entrez un texte : ")
inverse = ""

for char in texte:
    inverse = char + inverse

print(f"Texte inversé : {inverse}")