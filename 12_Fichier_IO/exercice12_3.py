# Journal de bord (mode append 'a')
act = input("Activité réalisée : ")

with open("journal.txt", "a", encoding="utf-8") as f:
    f.write(act + "\n")

print("Entrée ajoutée au journal.txt")