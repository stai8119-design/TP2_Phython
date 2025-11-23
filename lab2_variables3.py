
a= int(input("Saisir un entier "))
print(f"a={a}, id={id(a)}")
b=a
print(f"b=a -> b={b}, id={id(b)}") #b references meme objet que a
    
a=a+5
print(f"a=a+5 -> a={a}, id={id(a)}") #a reference un nouvel objet
print(f"b ne change pas -> b={b}, id={id(b)}") #b reference a l'ancien objet
print("\n")
    
    
L1=[]
enter_element=input("Saisir les élements d'une liste \n")

for element in enter_element.split():
   L1.append(element.strip())

L2=L1
print(f"L1={L1}, id={id(L1)}")
print(f"L2=L1 -> id={id(L2)}") #L2 reference sur meme objet que L1
L1.append(4)
print(f"L1.append(4) -> L1={L1}, id={id(L1)}") #L1 est modifié
print(f"L2={L2}, id={id(L2)}") #L2 aussi est modifié
