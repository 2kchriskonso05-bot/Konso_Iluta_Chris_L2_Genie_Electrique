# Masquer un mot-clé
texte = input("Entrez une phrase : ")
mot_secret = input("Mot à masquer : ")

masqué = texte.replace(mot_secret, "*" * len(mot_secret))
print(f"Résultat : {masqué}")