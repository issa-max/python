prix = float(input("Entrez le prix au compteur : "))
heure = int(input("Entrez l'heure de la course : "))
if heure >= 24 or heure < 0:
    print("erreur")
elif prix < 0:
    print("erreur")
elif heure >= 20 or heure < 6:
    prix = prix * 1.5
    print("{:.2f}".format(prix))
else:
    print("{:.2f}".format(prix))