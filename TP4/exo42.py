L1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Completez le programme a partir d'ici.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * /"""
val = -1
nb_occ = -1

for i in range(len(L1)):
    if L1.count(L1[i]) > nb_occ and L1[i] != val:
        val = L1[i]
        nb_occ = L1.count(L1[i])

print(f"Le nombre le plus frequent dans la liste est la : {val} ({nb_occ} x)")

""" ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
* Ne rien modifier apres cette ligne.
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** * 
"""
