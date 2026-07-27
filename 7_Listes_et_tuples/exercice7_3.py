# Statistiques simples
notes = [float(x) for x in input("Entrez des notes : ").split()]

if notes:
    print(f"Max : {max(notes)}")
    print(f"Min : {min(notes)}")
    print(f"Moyenne : {sum(notes) / len(notes):.2f}")