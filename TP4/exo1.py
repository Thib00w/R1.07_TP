lst_res = []
nb = float(input("Choisez un nb ->"))
for i in range(10):
    lst_res.append(nb*i)
    print(f"{nb} * {i} = {lst_res[i]}")