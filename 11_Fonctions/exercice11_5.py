# Générateur de mot de passe aléatoire
import random
import string

def generer_mdp(taille=10):
    caracteres = string.ascii_letters + string.digits
    return "".join(random.choice(caracteres) for _ in range(taille))

n = int(input("Longueur du mot de passe souhaitée : "))
print("Mot de passe généré :", generer_mdp(n))