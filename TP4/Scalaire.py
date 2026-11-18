nMax = 4
v1 = []
v2 = []
prod_sca = 0
n = int(input("Choisisez la taille effective des vecteurs -> "))
while not (1 <= n <= nMax):
    n = int(input(f"Choisisez une valeur entre 1 et {nMax} -> "))
print("Saisie du premier vecteur :")

for i in range(n):
    v1.append(int(input(f"v1[{i}] = ")))
print("Saisie du second vecteur")

for i in range(n):
    v2.append(int(input(f"v2[{i}] = ")))

for i in range(n):
    prod_sca += v1[i]*v2[i]
print(f"Le produit scalaire de v1 par v2 vaut {prod_sca}")