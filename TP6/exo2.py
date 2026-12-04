def ajouter_elt(lst, elt):  
    lst.append(elt)  
    return lst 

L1 = [i for i in range(1, 4)]
L2 = ajouter_elt(L1, 3)

print("---Elements de L1")
for e in L1:
    print(type(e))
    print(id(e))

print("---Elements de L2")
for e in L2:
    print(type(e))
    print(id(e))