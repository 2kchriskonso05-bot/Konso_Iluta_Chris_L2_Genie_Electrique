# Extraire le centre d'une chaîne
mot = input("Entrez un mot d'au moins 5 lettres : ")

if len(mot) >= 5:
    print(f"Partie centrale : {mot[2:-2]}")
else:
    print("Mot trop court.")