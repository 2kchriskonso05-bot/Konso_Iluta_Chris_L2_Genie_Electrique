# Générateur d'acronyme
phrase = input("Entrez un titre ou une phrase : ")
mots = phrase.split()
acronyme = "".join([m[0].upper() for m in mots if m])

print(f"Acronyme : {acronyme}")