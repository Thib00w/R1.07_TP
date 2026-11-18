lst_rep = []
for i in range(5):
    rep = input("Veuillez entrer la note du module 1 et le coefficient correspondant :").split(" ")
    lst_rep.append(float(rep[0]))
    lst_rep.append(int(rep[1]))

moyenne = 0
for splt in lst_rep:
    moyenne += splt[0]*splt[1]
moyenne /= len(lst_rep)

def inf_8(lst):
    for e in lst:
        if e[0] < 8:
            return True
    return False

if moyenne >= 10 and not inf_8(lst_rep):
    print(f"L'eleve est admis avec une moyenne de {moyenne}")
else:
    print("L'eleve n'est pas admis")