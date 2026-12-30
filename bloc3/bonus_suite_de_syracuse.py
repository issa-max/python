nbr = int(input("Entrez un nombre : "))
n = 0
nbrmax = nbr
while nbr != 1:
    if nbr % 2 == 0:
        nbr = nbr // 2
    else:
        nbr = 3 * nbr + 1
    if nbr > nbrmax:
        nbrmax = nbr
    n += 1
print(f"Nombre d'étapes : {n}")
print(f"Valeur maximale atteinte : {nbrmax}")