# Analyse de texte vers fichier
texte = input("Entrez une phrase : ")

with open("rapport.txt", "w", encoding="utf-8") as f:
    f.write("=== RAPPORT D'ANALYSE ===\n")
    f.write(f"Texte : {texte}\n")
    f.write(f"Mots : {len(texte.split())}\n")
    f.write(f"Caractères : {len(texte)}\n")

print("Analyse écrite dans rapport.txt")