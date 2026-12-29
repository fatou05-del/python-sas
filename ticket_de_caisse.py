article=input("article:")
prix=float(input("prix:"))
quantite=int(input("quantite:"))
remise =int(input("remise en %:"))
total=quantite*prix
remise=(total*10)//100
a_payer=total-remise
print(f"le total est:{total:.2f}")
print(f"la remise est:{remise:.2f}")
print(f"la somme a payer est:{a_payer:.2f}")