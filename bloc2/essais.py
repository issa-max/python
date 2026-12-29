nbr = int( input("Entrez un nombre : "))

if nbr % 2 == 0:
    print("Le nombre est pair.")
else:
    print("Le nombre est impair.")





age = int(input("Entrez votre âge : "))
if age >= 18:
    print("majeur")
else:
    print("mineur")


note = int(input("Entrez votre note : "))
note >= 0 and note <= 20
if note < 0 or note > 20:
    print("Note invalide.")
elif note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")
