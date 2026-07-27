# Vérification de conditions logiques
age = int(input("Entrez votre âge : "))
permis = input("Avez-vous le permis de conduire ? (oui/non) : ").strip().lower() == "oui"

# Conditions
peut_conduire = (age >= 18) and permis
est_mineur = not (age >= 18)

print(f"Droit de conduire une voiture : {peut_conduire}")
print(f"Est mineur : {est_mineur}")