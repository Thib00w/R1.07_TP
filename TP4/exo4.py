L1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Completez le programme a partir d'ici.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * /"""
dic_occ = {}
for nb in L1:
    if nb not in dic_occ:
        dic_occ[nb] = 0
        for e in L1:
            if nb == e:
                dic_occ[nb] += 1

val = -1
nb_occ = -1

for key, value in dic_occ.items():
    if nb_occ < value:
        val = key
        nb_occ = value

print(f"Le nombre le plus frequent dans la liste est la : {val} ({nb_occ} x)")

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Ne rien modifier apres cette ligne.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * 
"""
