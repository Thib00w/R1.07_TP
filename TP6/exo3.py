def mafct(a, b=5):  
    return a+b  

def ajouter_elt(lst=[1,2,3], elt=3):  
    lst.append(elt)  
    return lst

def add_char(ch="abc", elt="d"):
    return ch + elt

x=3  
print(ajouter_elt())
for _ in range(3):
    print(add_char()) 
print(mafct(x, 3)) # affiche 6  
print(mafct(x)) # affiche 8 – b n’est pas transmis, remplacé par 5