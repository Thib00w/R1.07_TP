dico = {"firstname" : "Thibaut",
        "name" : "Commeau",
        "promo" : 1,
        "group" : 21
}

dico2 = {"firstname" : "Thomas",
        "name" : "Bornert",
        "promo" : 1,
        "group" : 21
}

binome = {1 : dico,
          2 : dico2
}

print(f"Votre nom est {dico['name']} et votre prenom est {dico['firstname']}, vous faite partie de la promo {dico['promo']} et du groupe {dico['group']}")

print("Les clés du dictionnaire sont :")
for key in dico.keys():
    print(key)
print("Les valeurs du dictionnaire sont :")
for value in dico.values():
    print(value)
print("Les tuplets du dictionnaire sont :")
for tuple in dico.items():
    print(tuple)

print("Les étudiant formants le binome sont :")
for dict in binome.values():
    print(f"    - L'étudiant {dict['firstname']} {dict['name']} du groupe {dict['promo']}{dict['group']}")