# Calculatrice via fonction
def calculer(a, b, op):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b if b != 0 else "Erreur (div par 0)"
    return "Opérateur invalide"

x = float(input("Nombre 1 : "))
y = float(input("Nombre 2 : "))
operation = input("Opération (+, -, *, /) : ")

print("Résultat :", calculer(x, y, operation))