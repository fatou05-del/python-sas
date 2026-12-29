note=float(input("saisir une note:"))
if  note>=16 and note<=20:
    print("très bien.")
elif note<16 and note>=14:
    print("bien.")
elif note<14 and note>=12:
    print("assez bien.")
elif note<12 and note>=10:
    print("passable.")
elif note<10 and note>=0:
    print("non admis.")
else:
    print("note invalide.")