def salaire(nb_heure: int):
    solde = 0
    salaire_horraire = 13
    for heure in range(1, nb_heure+1):
        if heure <= 160:
            solde += salaire_horraire
        if 160 < heure <= 200:
            solde += salaire_horraire + (salaire_horraire*0.25)
        elif heure > 200:
            solde += salaire_horraire + salaire_horraire*0.5
    return solde

nb_heure = int(input("Combien d'heures a travailler l'ouvrier : "))
print(salaire(nb_heure))