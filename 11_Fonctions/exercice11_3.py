# Test de palindrome
def est_palindrome(mot):
    mot_epure = mot.lower().replace(" ", "")
    return mot_epure == mot_epure[::-1]

mot = input("Entrez un mot : ")
print("Est un palindrome ?" , est_palindrome(mot))