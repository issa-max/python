a = float(input("Entrez le premier nombre : "))
b = float(input("Entrez le deuxième nombre : "))
c = float(input("Entrez le troisième nombre : ")) 

if a == 0 or b == 0 or c == 0:
    print("nul.")
elif a > 0 and b > 0 and c > 0:
    print("positif.")
else:
    print("négatif.")