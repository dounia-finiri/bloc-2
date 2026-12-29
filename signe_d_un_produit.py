a=int(input("Donner un nombre a:"))
b=int(input("Donner un nombre b:"))

if a==0 or b==0:
    print("le produit est null")


elif a<0 and b<0:
    print("le produit est positif")

elif a>0 and b<0:
    print("le produit est négatif")

elif a<0 and b>0:
    print("le produit est négatif")
else:
    print("le produit est positif")
    