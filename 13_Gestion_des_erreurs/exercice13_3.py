# Ouverture de fichier protégée
nom_f = input("Nom du fichier à ouvrir : ")

try:
    with open(nom_f, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Erreur : Fichier inexistant.")