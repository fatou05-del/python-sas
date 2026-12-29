prix=float(input("donner le prix:"))
heure=int(input("donner l'heure:"))
if (prix<0  or heure>23):
     print("erreur")
elif heure>=20 or heure<=5 :
     àpayer = prix*1.5
     print (f"prix à payer:{àpayer:.2f}DH")

else:
     print (f"prix à payer:{prix:.2f}DH")
