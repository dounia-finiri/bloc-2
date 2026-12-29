#1_____________
note=int(input("Donner une note:"))

if note % 2 == 0:
  print("le nombre est paire")

else:
    print("le nombre est impaire")

#2______________
age = int(input("Donner Ton age:"))

if age >= 18:
   print("majeur")
else:
    print("mineur")

#4_________________
note=int(input("Donner une note:"))

if note>=10 and note <20:
    print("Admis")
elif note <10 and note >0:
    print("non admis")
else:
    print("Donner une note entre 0 et 20")
