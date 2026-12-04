import random  
## Fonction generer(nbr, vmin, vmax) pour générer un tableau de 'nbr' valeurs  
## comprises entre 'vmin' et 'vmax'  
def generer(nbr, vmin, vmax):
    return [random.randint(vmin, vmax) for _ in range(nbr)]

## Fonction combienInferieur(table, vseuil) pour compter le nombre de valeurs  
## d'un tableau 'table' inférieures à la valeur 'vseuil'  
def combienInferieur(table, vseuil):
    count = 0
    for e in table:
        if e < vseuil:
            count += 1
    return count

nb = int(input('Choisi un nb entier pour la lgr de la liste : '))
vmin = int(input('Choisi un nb entier de la valeur minimal des nb choisis : '))
vmax = int(input('Choisi un nb entier de la valeur maximal des nb choisis : '))
choice = input("vous voulez préciser le seuil ?")
if choice == 'Oui' or choice == 'O':
    vseuil = int(input('Choisi un nb entier de la valeur du seuil de recherche : '))
else:
    vseuil = 30
print(f"Générer {nb} nombres entiers entre 0 et 100") 
tab = generer(nb, vmin, vmax)  
tab.sort()  
print(tab)  
total = combienInferieur(tab, vseuil)  
print(f"Il y en a {total} inférieurs à {vseuil}")