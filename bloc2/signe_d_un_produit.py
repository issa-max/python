x = float(input("Entrez le premier nombre : "))
y = float(input("Entrez le deuxième nombre : "))

if x == 0 or y == 0:
    print("nul.")
elif (x > 0 and y > 0) or (x < 0 and y < 0):
    print("positif.")
else:
    print("négatif.")