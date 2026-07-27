# Sauvegarder un bilan de notes
notes = [float(x) for x in input("Entrez les notes : ").split()]
moyenne = sum(notes) / len(notes) if notes else 0

with open("statistiques.txt", "w", encoding="utf-8") as f:
    f.write(f"Notes : {notes}\n")
    f.write(f"Moyenne : {moyenne:.2f}\n")

print("Rapport enregistré dans statistiques.txt")