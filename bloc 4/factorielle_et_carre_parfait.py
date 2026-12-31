def factorielle(n):
    produit=1
    for i in range(1,n+1):
        produit=produit*i
    return produit

def est_carre_parfait(nombre):
     i=0
     while i*i<=nombre:
    
        if i*i==nombre:
         return True
        i=i+1
    
     else:
       return False
     if i*i==0:
       return True
     
#print (factorielle(5))
print(est_carre_parfait(50))
#assert factorielle(5) == 120
#assert factorielle(0) == 1
#assert est_carre_parfait(49)==True
#assert est_carre_parfait(50)==False

       