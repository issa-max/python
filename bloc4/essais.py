#ex1

# Dans le deuxième exemple, la fonction double_affiche(x) utilise print(x * 2) pour afficher le résultat à l’écran,
#  mais elle ne contient pas d’instruction return. Comme elle ne renvoie aucune valeur exploitable au programme, 
# Python lui attribue automatiquement None lorsqu’on affecte le résultat de l’appel à la variable a.



#ex2
# def double(x):
#     return x * 2


# assert double(0) == 0
# assert double(4) == 99 
# assert double(-1) == -2
# print("tout va bien")


# AssertionError


#ex3

# note = float(input("Entrez une note : "))
# def mention(note):
#     if note < 0 or note > 20:
#         return "Note invalide"
#     elif note < 10:
#         return "Insuffisant"
#     elif note < 12:
#         return "Passable"
#     elif note < 14:
#         return "Assez bien"
#     elif note < 16:
#         return "Bien"
#     else:
#         return "Très bien"


# assert mention(8) == "Insuffisant"
# assert mention(12.5) == "Assez bien"
# assert mention(17) == "Très bien"

# print(mention(note))