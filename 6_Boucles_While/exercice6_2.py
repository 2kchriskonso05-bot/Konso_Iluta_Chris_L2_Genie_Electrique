# Menu interactif
choix = ""

while choix != "0":
    print("\n--- MENU ---")
    print("1. Saluer")
    print("2. Calculer la somme de deux nombres")
    print("0. Quitter")
    choix = input("Choisissez une option : ")

    if choix == "1":
        print("Bonjour !")
    elif choix == "2":
        a = float(input("Nombre 1 : "))
        b = float(input("Nombre 2 : "))
        print(f"Somme : {a + b}")