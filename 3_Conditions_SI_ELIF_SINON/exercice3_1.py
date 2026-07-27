# Vérificateur d'âge et de nationalité
age = int(input("Entrez votre âge : "))
pays = input("Entrez votre pays : ").strip().lower()

if age >= 18 and (pays == "congo" or pays == "cameroun"):
    print("Inscription autorisée.")
elif age < 18:
    print("Vous devez avoir au moins 18 ans.")
else:
    print("Programme réservé aux ressortissants du Congo ou du Cameroun.")