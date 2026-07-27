# Filtre de carrés
carres = [i**2 for i in range(1, 21)]

print("Tous les carrés (1 à 20) :", carres)
print("Carrés supérieurs à 100 :")
for val in carres:
    if val > 100:
        print(val, end=" ")
print()