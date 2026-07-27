# Fonction statistique
def stats(liste):
    return sum(liste), sum(liste) / len(liste), max(liste)

valeurs = [float(x) for x in input("Entrez des nombres : ").split()]
s, m, mx = stats(valeurs)
print(f"Somme : {s}, Moyenne : {m:.2f}, Max : {mx}")