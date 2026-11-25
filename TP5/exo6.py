def taille_chaine(txt : str):
    count = 0
    for _ in txt:
        count += 1
    return count

def voyelle(txt: str):
    voyelle = ('a', 'e', 'o', 'i', 'u', 'y')
    count = 0
    for i in range(taille_chaine(txt)-1):
       if txt[i] in voyelle:
           count += 1
    return count*100/taille_chaine(txt)

def wagonIsIn(txt: str, motif: str = "wagon"):
    n = taille_chaine(txt)
    m = taille_chaine(motif)
    if m > n or m == 0:
        return -1
    for i in range(n - m + 1):
        j = 0
        while j < m and txt[i + j] == motif[j]:
            j += 1
        if j == m:
            return i

    return -1

def occ_wagon(txt: str, motif: str = "wagon"):
    count = 0
    running = True
    while running:
        idx_motif = wagonIsIn(txt)
        if idx_motif != -1:
            new_idx = idx_motif + taille_chaine(motif)
            txt = txt[new_idx:]
            count += 1
        else:
            running = False
    return count

if __name__ == "__main__":
    lst_test = ["Le wagon bleu est rapide.",  
                "Un petit wagon roule vite.",  
                "Le ciel est bleu, comme un wagon.",  
                "Wagon après wagon, le train avance.",  
                "Il y a cinq wagons dans le train.",
                "La locomotive tire les wagons.",
                "Wagon, wagon, wagon, ciel bleu.",  
                "Le train avance avec ses wagons.",  
                "Un wagon rouge file à toute vitesse.",  
                "Le wagon jaune transporte des marchandises."
                ]
    for test in lst_test:
        taille = taille_chaine(test)
        pct_voy = voyelle(test)
        premier_idx = wagonIsIn(test)
        nb_occ = occ_wagon(test)
        print(f"{test} | {taille} | {round(pct_voy, 1)} % | {premier_idx} | {nb_occ}")