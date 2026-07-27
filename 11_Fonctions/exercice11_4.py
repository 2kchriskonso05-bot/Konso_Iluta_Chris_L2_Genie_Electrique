# Convertisseur de devises
def convertir_usd(montant):
    return montant * 0.93, montant * 610, montant * 0.79

usd = float(input("Montant en USD : "))
eur, cfa, gbp = convertir_usd(usd)
print(f"{usd} USD = {eur:.2f} EUR | {cfa:.2f} CFA | {gbp:.2f} GBP")