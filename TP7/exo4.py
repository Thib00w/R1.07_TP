def assurance(age, annee_permis, nb_accidents, anciennete):
    if nb_accidents < 0:
        return 'anomalie'
    if anciennete < 0:
        return 'anomalie'
    if age < 16:
        return 'anomalie'
    if annee_permis > 2026:
        return 'anomalie'
    if 2026 - anciennete < annee_permis:
        return 'anomalie'
    tarifs_base = {
        "jeune": ["rouge",  "refus",  "refus", "refus"],
        "intermediaire": ["orange", "rouge",  "refus", "refus"],
        "confirme": ["vert",   "orange", "rouge", "refus"]
    }
    amelioration = {
        "rouge": "orange",
        "orange": "vert",
        "vert": "bleu"
    }
    indice = min(nb_accidents, 3)
    if age < 25 and annee_permis-2026 < 2:
        tarif = tarifs_base["jeune"][indice]
    elif age >= 25 and annee_permis-2026 > 2:
        tarif = tarifs_base["confirme"][indice]
    else:
        tarifs = tarifs_base['intermediaire'][indice]

    if tarif != 'refus' and anciennete > 1:
        tarif = amelioration[tarif]
    return tarif

nb_client = int(input("Nb client -> "))
dico_res = {}
for _ in range(nb_client):
    nom = input(f"Nom du client n°{_} -> ")
    age = int(input(f"Age du client n°{_} -> "))
    annee_permis = int(input(f"Annee du permis du client n°{_} -> "))
    nb_accidents = int(input(f"Nb d'accidents du client n°{_} -> "))
    anciennete = int(input(f"Anciennete du client n°{_} -> "))
    dico_res[nom] = assurance(age, annee_permis, nb_accidents, anciennete)

print(f"Voici les resultats: \n{dico_res}")