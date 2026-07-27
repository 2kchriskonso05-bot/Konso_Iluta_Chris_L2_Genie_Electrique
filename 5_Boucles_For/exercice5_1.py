# Table de multiplication
n = int(input("Entrez un nombre : "))

print(f"=== Table de {n} ===")
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")