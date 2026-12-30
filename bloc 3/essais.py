#question 1
# total=6
total=0
for n in range(1,4):
    total= total+n
    print("tour",n,"total",total)

#question 2
n=1
while n<=3:
   n=n+1
   print("n à la sortie:",n)
#si on enlève n=n+1, le terminal affiche la valeur initiale de n infiniment.parce que avec 
#while la boucle s'arrete que lorsque la condition est fausse. et comme on n' a pas 
# incrémenté le n, sa valeur n'évolue pas et reste toujours vrai
#la boucle s'arrete seulement manuellement

#question 3
#le programme va afficher 1,2,3 va sauter 4 puis continuer avec 5,6 et7

for n in range(1,10):
    if n==4:
        continue
    if n==8 :
        break
    print(n)
# question 4
while True:
    mot = input("Tape un mot  : ")
    if mot == "stop":
        break
    print("Tu as tapé :", mot)