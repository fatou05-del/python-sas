volume=float(input("saisir lr volume en m3:"))
if volume>=0 and volume<=6:
    prix=volume*2
    
elif volume<=20:
    prix= 6*2 + (volume-6)*5
else:
    prix = 6*2 + 20*5+(volume-20)*8
print(f"à payer:{prix:.2f}DH")
