vlm = float(input("Entrez le volume d'eau consommé : "))
if vlm <= 6:
    facture = vlm * 2
elif vlm <= 20:
    facture = 6 * 2 + (vlm - 6) * 5
else:
    facture = 6 * 2 + 14 * 5 + (vlm - 20) * 8
print(f"La facture d'eau est de {facture} DH.")