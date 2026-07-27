# Arbre décisionnel santé
fievre = input("Avez-vous de la fièvre ? (oui/non) : ").strip().lower()

if fievre == "oui":
    douleurs = input("Avez-vous des douleurs ? (oui/non) : ").strip().lower()
    if douleurs == "oui":
        print("Consultez un médecin rapidement.")
    else:
        print("Surveillez votre température.")
else:
    toux = input("Avez-vous de la toux ? (oui/non) : ").strip().lower()
    if toux == "oui":
        print("Repos conseillé.")
    else:
        print("Vous semblez en bonne santé !")