# Jeu devine le nombre
import random

secret = random.randint(1, 100)
essai = None

while essai != secret:
    essai = int(input("Devinez le nombre (1 à 100) : "))
    if essai < secret:
        print("C'est plus grand !")
    elif essai > secret:
        print("C'est plus petit !")

print("Bravo ! Vous avez trouvé.")