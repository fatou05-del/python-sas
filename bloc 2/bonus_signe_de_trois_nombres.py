nb1=float(input("saisir le premier nombre:"))
nb2=float(input("saisir le deuxieme nombre:"))
nb3=float(input("saisir le deuxieme nombre:"))
if nb1==0 or nb2==0 or nb3==0:
    print("le produit est nul.")
elif (nb1>0 and nb2>0 and nb3>0) or (nb1<0 and nb2<0 and nb3>0) or(nb1>0 and nb2<0 and nb3<0)or(nb1<0 and nb2>0 and nb3<0):
    print("le produit est positif.")
else:
    print("le produit est négatif.")