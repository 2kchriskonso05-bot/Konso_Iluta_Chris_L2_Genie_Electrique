# Choix de menu restaurant
plat = input("Choix du plat (viande/poisson/végétarien) : ").strip().lower()

if plat == "viande":
    cuisson = input("Cuisson (saignant/à point/bien cuit) : ").strip().lower()
    print(f"Option validée : Viande {cuisson}.")
elif plat == "poisson":
    sauce = input("Sauce (citron/beurre) : ").strip().lower()
    print(f"Option validée : Poisson sauce {sauce}.")
elif plat == "végétarien":
    choix = input("Option (salade/pâtes) : ").strip().lower()
    print(f"Option validée : Plat végétarien ({choix}).")
else:
    print("Choix invalide.")