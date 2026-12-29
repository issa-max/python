article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise_pct = float(input("Remise en % : "))

total = prix * quantite
remise_dh = total * remise_pct / 100
a_payer = total - remise_dh

print(f"{quantite} x {article}")
print(f"Total   : {total:.2f} DH")
print(f"Remise  : {remise_dh:.2f} DH")
print(f"À payer : {a_payer:.2f} DH")