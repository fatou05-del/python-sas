#question 1 a vaut none parce qu il n y a pas de return dans la fonction ou 
# on l a defini. Le print sert seulement à montrer une valeur à lecran 

#question 2
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")
# ça affiche assertion erreur

#question 3
def mention(note):
    
    if  note>=16 and note<=20:
     return("très bien.")
    elif note<16 and note>=14:
     return("bien.")
    elif note<14 and note>=12:
     return("assez bien.")
    elif note<12 and note>=10:
     return("passable.")
    elif note<10 and note>=0:
     return("non admis.")
    else:
     return("note invalide.")
note=int(input("saisir une note:"))
mention= mention(note)
print (mention)

