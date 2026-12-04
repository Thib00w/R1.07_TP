chaine_etudiants = """213615200;BESNIER;JEAN 
                      213565488;DUPOND;MARC 
                      214665555;DURAND;JULIE"""

lines = chaine_etudiants.split('\n')
print(lines)
dico = {}
for line in lines:
    line = line.strip().split(';')
    dico[line[0]] = line[2] + ' ' + line[1]

print(dico)