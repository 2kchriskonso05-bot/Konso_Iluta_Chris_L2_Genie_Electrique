# Calculateur de frais de livraison
panier = float(input("Montant du panier ($) : "))

if panier >= 100:
    frais = 0
elif panier >= 50:
    frais = 5
else:
    frais = 10

print(f"Frais de livraison : {frais} $")
print(f"Total à payer : {panier + frais:.2f} $")