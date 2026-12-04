ventes={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21} 

def nb_vente(dico:dict):
    somme = 0
    for value in dico.values():
        somme += value
    return somme

def best_client(dico:dict):
    best_vente = 0
    best_c = []
    for client, vente in dico.items():
        if best_vente < vente:
            best_vente = vente
            best_c = [client]
        elif best_vente == vente:
            best_c.append(client)
    return best_c