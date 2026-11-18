L1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Completez le programme a partir d'ici.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * /"""
lst_val = []
lst_occ = []
for nb in L1:
    count = 0
    if nb not in lst_val:
        lst_val.append(nb)
        for nb2 in L1:
            if nb2 == nb:
                count += 1
        lst_occ.append(count)

val = -1
nb_occ = -1

for i in range(len(lst_val)):
    if lst_occ[i] > nb_occ:
        nb_occ = lst_occ[i]
        val = lst_val[i]

print(f"Le nombre le plus frequent dans la liste est la : {val} ({nb_occ} x)")

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Ne rien modifier apres cette ligne.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * 
"""