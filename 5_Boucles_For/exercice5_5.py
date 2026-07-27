# Compteur de voyelles
mots = input("Entrez des mots séparés par un espace : ").split()
voyelles = "aeiouyAEIOUY"
total = 0

for mot in mots:
    for lettre in mot:
        if lettre in voyelles:
            total += 1

print(f"Nombre total de voyelles : {total}")