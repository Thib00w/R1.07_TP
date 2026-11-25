def rendu_monnaie(a_rendre: int):
    MONNAIES = (100, 50, 10, 2, 1)
    nb_a_rendre = {key: 0 for key in MONNAIES}
    for monnaie in MONNAIES:
        count = 0
        while a_rendre - monnaie > 0:
            count += 1
            a_rendre -= monnaie
        nb_a_rendre[monnaie] = count
    return nb_a_rendre

if __name__ == "__main__":
    dico_rendu = rendu_monnaie(45367)
    print(f"627 euros,c'est donc {dico_rendu[100]} billets de 100, {dico_rendu[50]} de 50, {dico_rendu[10]} de 10, {dico_rendu[2]} de 2 et {dico_rendu[1]} pièce 1. ")