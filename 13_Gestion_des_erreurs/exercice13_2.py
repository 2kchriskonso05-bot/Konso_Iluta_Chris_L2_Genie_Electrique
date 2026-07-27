# Saisie sécurisée d'un entier
try:
    val = int(input("Entrez un nombre entier : "))
except ValueError:
    print("Erreur : La valeur saisie n'est pas un nombre entier.")
else:
    print(f"Saisie réussie : {val}")