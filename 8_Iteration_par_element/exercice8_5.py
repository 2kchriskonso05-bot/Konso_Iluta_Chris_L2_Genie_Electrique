# Extraction de consonnes
texte = input("Entrez un texte : ")
voyelles = "aeiouyAEIOUY"

consonnes = [c for c in texte if c.isalpha() and c not in voyelles]
print("Consonnes trouvées :", "".join(consonnes))