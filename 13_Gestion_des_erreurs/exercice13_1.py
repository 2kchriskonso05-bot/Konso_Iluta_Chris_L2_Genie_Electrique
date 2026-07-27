# Protection contre la division par zéro
try:
    a = float(input("Nombre 1 : "))
    b = float(input("Nombre 2 : "))
    res = a / b
except ZeroDivisionError:
    print("Erreur : Impossible de diviser par zéro !")
else:
    print(f"Résultat : {res}")