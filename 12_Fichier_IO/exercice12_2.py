# Fichier table de multiplication
n = int(input("Nombre : "))

with open("table.txt", "w", encoding="utf-8") as f:
    for i in range(1, 13):
        f.write(f"{n} x {i} = {n * i}\n")

print("Fichier table.txt généré.")