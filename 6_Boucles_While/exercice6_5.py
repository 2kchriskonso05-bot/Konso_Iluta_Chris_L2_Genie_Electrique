# Calcul de factorielle
n = int(input("Entrez un nombre entier positif : "))
while n < 0:
    n = int(input("Veuillez entrer un nombre >= 0 : "))

fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1

print(f"Factorielle de {n} = {fact}")