# Validation avec exception personnalisée
while True:
    try:
        n = int(input("Entrez un nombre positif : "))
        if n < 0:
            raise ValueError("Le nombre ne peut pas être négatif.")
        break
    except ValueError as e:
        print(f"Saisie invalide : {e}")

print(f"Nombre retenu : {n}")