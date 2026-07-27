# Filtre sur liste de tuples
etudiants = [("Alice", 16), ("Paul", 9), ("Sara", 18), ("John", 12)]

print("Étudiants avec une note >= 15 :")
for nom, note in etudiants:
    if note >= 15:
        print(f"- {nom} : {note}/20")