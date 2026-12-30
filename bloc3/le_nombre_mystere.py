nbr = int(input("Entrez un nombre : "))
n = 0
while nbr != 37:
    if nbr < 37:
        print("Trop petit")
        n += 1
    else:
        print("Trop grand")
        n += 1
    nbr = int(input("Entrez un nombre : "))
n += 1    
print(f"{n} essais.")