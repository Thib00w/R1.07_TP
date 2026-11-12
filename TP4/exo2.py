# Demande le nombre d'étudiants à l'utilisateur 
nombreEtudiants = int(input("Donnez le nombre d'etudiants : ")) 
moyenne = 0.0 
# déclaration d’une liste vide qui va contenir autant de notes 
# que d'étudiants 
notes = [] 

for i in range(nombreEtudiants):
    note = float(input(f"Note étudiant {i} : "))
    notes.append(note)
    moyenne += note

moyenne /= nombreEtudiants

print("Numéro de l'étudiant | note | écart a la moyenne")
for i in range(nombreEtudiants):
    print(f"{i} | {notes[i]} | {notes[i] - moyenne}")