note = float(input("Entrez la note : "))

if note < 0 or note > 20:
    print("Note invalide.")
elif note >= 16:
    print("très bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("assez bien")
elif note >= 10:
    print("passable")  
else:
    print("Non admis")