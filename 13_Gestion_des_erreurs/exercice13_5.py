# Bloc try / except / else / finally
import math

try:
    x = float(input("Entrez un nombre : "))
    if x < 0:
        raise ValueError("Racine d'un nombre négatif impossible dans R.")
    racine = math.sqrt(x)
except ValueError as err:
    print(f"Erreur : {err}")
else:
    print(f"Racine carrée = {racine:.2f}")
finally:
    print("Fin du programme.")