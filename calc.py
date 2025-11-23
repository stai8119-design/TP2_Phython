
print("menu d’opérations")
print("1. Addition")
print("2. Soustraction")
print("3. Multiplication")
print("4. Division")
choix = input("veuillez choisir une opération (1/2/3/4)")
x = float(input("Saisir un premier nombre"))
y = float(input("Saisir un deuxieme nombre"))
if choix == "1" :
    print(f"{x}+{y}={x+y}")
elif choix == "2" :
    print(f"{x}-{y}={x-y}")
elif choix == "3" :
    print(f"{x}*{y}={x*y}")
elif choix == "4" :
    if y != 0 :
        print(f"{x}/{y}={x/y}")
    else :
        print("Erreur : division par zéro")
        
else :
         print("choix introuvable")