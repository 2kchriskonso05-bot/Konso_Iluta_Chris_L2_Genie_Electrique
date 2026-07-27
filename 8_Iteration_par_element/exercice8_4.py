# Filtrer mots longs
mots = input("Entrez une phrase : ").split()
compte = 0

for m in mots:
    if len(m) > 5:
        compte += 1

print(f"Mots de plus de 5 lettres : {compte}")