# Parcours de liste de dictionnaires
livres = [
    {"titre": "Python débutant", "auteur": "Dupont", "annee": 2008},
    {"titre": "Maîtriser Python", "auteur": "Durand", "annee": 2015},
    {"titre": "Python avancé", "auteur": "Martin", "annee": 2021}
]

print("Livres publiés après 2010 :")
for livre in livres:
    if livre["annee"] > 2010:
        print(f"- {livre['titre']} ({livre['annee']}) par {livre['auteur']}")