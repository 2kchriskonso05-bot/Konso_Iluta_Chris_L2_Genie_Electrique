# Validation d'email Gmail
email = input("Entrez votre email : ").strip()

if email.endswith("@gmail.com"):
    print("Adresse Gmail valide.")
else:
    print("Adresse non valide ou différente de Gmail.")