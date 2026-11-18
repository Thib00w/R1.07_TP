def est_bissextile(annee: int):
    return (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0


def date_correct(date: list):
    if len(date) != 8:
        return False

    jour = date[0] * 10 + date[1]
    mois = date[2] * 10 + date[3]
    annee = date[4] * 1000 + date[5] * 100 + date[6] * 10 + date[7]

    if not (1 <= mois <= 12):
        return False

    if est_bissextile(annee):
        jours_par_mois = [31, 29 , 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    else:
        jours_par_mois = [31, 28 , 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    return 1 <= jour <= jours_par_mois[mois - 1]


if __name__ == "__main__":
    assert date_correct([3, 1, 0, 2, 1, 9, 9]) == False        
    assert date_correct([3, 1, 0, 4, 1, 0, 0, 0]) == False   
    assert date_correct([3, 2, 0, 5, 2, 0, 2, 0]) == False   
    assert date_correct([3, 0, 0, 3, 2, 0, 2, 1]) == True      
    assert date_correct([2, 9, 0, 2, 2, 0, 2, 2]) == False  
    assert date_correct([2, 9, 0, 2, 2, 0, 2, 4]) == True      
    assert date_correct([2, 9, 0, 2, 1, 9, 0, 0]) == False     
    assert date_correct([2, 9, 0, 2, 2, 0, 0, 0]) == True    
    print("Tous les tests passent")
    # Partie quizz
    print(date_correct([1,2,0,7,1,9,2,3]))
    print(date_correct([3,1,0,4,1,9,9,9]))
    print(date_correct([2,9,0,2,2,0,2,2]))
    print(date_correct([2,8,0,2,2,0,0,2]))
    print(date_correct([3,1,0,6,2,0,2,3]))
    print(date_correct([3,2,0,5,2,0,2,4]))
    print(date_correct([0,0,0,5,2,0,2,2]))