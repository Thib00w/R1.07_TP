from statistics import mean, median, stdev
ventes = { 
    'janvier': [120, 140, 160, 180], 
    'février': [110, 130, 150, 170], 
    'mars': [100, 120, 140, 160], 
    'avril': [90, 110, 130, 150] 
} 

def calculer_statistiques(ventes: dict, **autres_mois):
    tous_mois = dict(ventes)
    for mois, lst in autres_mois.items():
        if mois in tous_mois:
            tous_mois[mois] += lst
        else:
            tous_mois[mois] = lst
    new_dict = {}
    for key, lst in tous_mois.items():
        new_dict[key] = (mean(lst), median(lst), round(stdev(lst), 2))
    return new_dict

print(calculer_statistiques(ventes))
resultat = calculer_statistiques( ventes,janvier=[190, 110, 30, 150], 
mai=[200, 220, 240, 260]) 
print(resultat)