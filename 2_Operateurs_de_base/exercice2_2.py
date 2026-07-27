# Calcul du quotient entier, du reste (modulo) et d'une puissance
nombre = int(input("Entrez un nombre entier : "))
diviseur = int(input("Entrez un diviseur entier : "))

quotient_entier = nombre // diviseur
reste = nombre % diviseur
puissance = nombre ** 2

print(f"Quotient entier de {nombre} // {diviseur} = {quotient_entier}")
print(f"Reste (modulo) de {nombre} % {diviseur} = {reste}")
print(f"{nombre} élevé au carré = {puissance}")