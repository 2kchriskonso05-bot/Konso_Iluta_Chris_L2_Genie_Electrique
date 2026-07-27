# Compteur de mot
texte = input("Entrez un texte : ").lower()
mot = input("Mot recherché : ").lower()

print(f"Le mot '{mot}' apparaît {texte.count(mot)} fois.")