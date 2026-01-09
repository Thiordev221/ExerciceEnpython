
# Exercice 1 : Gestion des notes et des étudiants

# 1. Stocker une liste d'au moins 10 notes
notes = [14, 18, 10, 15, 9, 13, 17, 11, 16, 12]

# 2. Afficher l'ensemble des notes
print("Ensemble des notes initiales :")
print(notes)
print("-" * 30)

# 3. Remplacer la cinquième note par 12
# L'indexation commence à 0, donc la 5ème note est à l'index 4
notes[4] = 12
print("Liste après remplacement de la 5ème note par 12 :")
print(notes)
print("-" * 30)

# 4. Ajouter la note 15 à la liste
notes.append(15)
print("Liste après ajout de la note 15 :")
print(notes)
print("-" * 30)

# 5. Afficher les notes une par une
print("Affichage des notes une par une :")
for note in notes:
    print(f"Note : {note}")
print("-" * 30)

# 6. Listes de listes
# Pour chaque note, ajouter le nom, le prénom, l'âge et l'admission de l'étudiant
# Structure : [nom, prénom, âge, admission, note]
etudiants = [
    ["Dupont", "Jean", 20, "Admis", notes[0]],
    ["Martin", "Alice", 21, "Admis", notes[1]],
    ["Bernard", "Luc", 19, "Admis", notes[2]],
    ["Thomas", "Marie", 22, "Admis", notes[3]],
    ["Petit", "Pierre", 20, "Admis", notes[4]],
    ["Robert", "Julie", 21, "Admis", notes[5]],
    ["Richard", "Paul", 19, "Admis", notes[6]],
    ["Durand", "Sophie", 22, "Admis", notes[7]],
    ["Dubois", "Marc", 20, "Admis", notes[8]],
    ["Moreau", "Claire", 21, "Admis", notes[9]],
    ["Lefebvre", "Thomas", 19, "Admis", notes[10]]
]

# Afficher pour chaque étudiant les informations saisies
print("Informations complètes de chaque étudiant :")
for e in etudiants:
    print(f"Nom: {e[0]}, Prénom: {e[1]}, Âge: {e[2]}, Statut: {e[3]}, Note: {e[4]}")
print("-" * 30)

# Afficher pour chaque étudiant le nom et l'âge
print("Nom et âge de chaque étudiant :")
for e in etudiants:
    print(f"Étudiant : {e[0]}, Âge : {e[2]} ans")