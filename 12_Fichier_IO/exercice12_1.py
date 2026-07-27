# Écrire une liste dans un fichier
utilisateurs = []
while True:
    nom = input("Nom d'utilisateur ('stop' pour finir) : ")
    if nom.lower() == "stop": break
    utilisateurs.append(nom)

with open("utilisateurs.txt", "w", encoding="utf-8") as f:
    for u in utilisateurs:
        f.write(u + "\n")

print("Sauvegardé dans utilisateurs.txt")