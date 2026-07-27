# Masquage de numéro
num = input("Entrez un numéro de téléphone : ")

if len(num) > 3:
    print(f"Masqué : {'*' * (len(num) - 3) + num[-3:]}")
else:
    print(num)