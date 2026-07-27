# Moyenne dynamique
somme = 0
compte = 0

while True:
    val = float(input("Entrez une note (-1 pour terminer) : "))
    if val == -1:
        break
    somme += val
    compte += 1

if compte > 0:
    print(f"Moyenne : {somme / compte:.2f}")
else:
    print("Aucune note saisie.")