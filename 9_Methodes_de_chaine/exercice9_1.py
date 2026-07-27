# Nettoyage de texte
chaine = input("Entrez une phrase : ")
propre = chaine.strip().lower().replace(".", "!")
print(f"Texte nettoyé : {propre}")