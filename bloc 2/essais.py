x=int(input("saisir un nombre:"))
if x % 2==0:
    print("le nombre est pair")

else:
    print ("le nombre est impair") 
#test note
note= 16
if note >= 10:
    print("passable")
elif note>=14:
    print("bien")
else:
    print("non admis")
# 16 donne passable parce que à la premiere qu on dition vraie à partir du haut, la recherche s arrete. donc ça s'arrete
# à passable puisque 16 est superieur  à 10
note= int(input("saisir la note:"))
#ecriture condition
print(note>=0 and note<=20)