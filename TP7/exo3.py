lst = ["Alice", "Bob", "Charlie"]

def nb_lettre(lst):
    chaine_str = ""
    dico = {}
    for e in lst:
        chaine_str += e
    chaine_str = chaine_str.lower()
    for char in chaine_str:
        if char not in dico.keys():
            dico[char] = chaine_str.count(char)
    return dico

print(nb_lettre(lst))
assert nb_lettre(lst) == {'a': 2, 'b': 2, 'c': 2, 'e': 2, 'h': 1, 'i': 2, 'l': 2, 'o': 1, 'r': 1}