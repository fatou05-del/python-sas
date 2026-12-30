secret=37
compteur=0
while True:
    x = int(input("ton nombre :"))
    compteur = compteur + 1
    if x>secret:
        print("trop grand")
    elif x<secret:
        print("trop petit")
    else:
        
            print(f"{compteur} essais")
            break
       
