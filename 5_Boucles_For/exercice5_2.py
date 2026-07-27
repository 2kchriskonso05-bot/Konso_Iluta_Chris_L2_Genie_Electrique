# Somme des nombres pairs
nombres = [int(x) for x in input("Entrez des nombres séparés par des espaces : ").split()]
somme_pairs = 0

for num in nombres:
    if num % 2 == 0:
        somme_pairs += num

print(f"Somme des nombres pairs : {somme_pairs}")