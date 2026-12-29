note=float(input("Donner une note :"))

if note>=16 and note <20:
    print("Très bien")

elif note>=14 and note<16:
    print("Bien")

elif note>=12 and note<14:
    print("Assez bien")

elif note>=10 and note<12:
    print("Assez bien")
elif note <=10 and note>0:
    print("Non Admis")

else:
    print("Note invalide")