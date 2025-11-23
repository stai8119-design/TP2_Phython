
temp=float(input("Entrer la temperature en Celsius\n"))
temp_fahr=(temp*(9/5))+32
temp_kelv=temp+273.15

print(f"{temp}°C = {temp_fahr}°F = {temp_kelv}k")

print("\n")

print("Choisir un type de conversion")
print("1. Celsius vers Fahrenheit")
print("2. Fahrenheit vers Celsius")

choix= input("Entrer 1 ou 2\n")
if choix=="1":
    temp_cel=float(input("Donner la température en Celsius\n"))
    temp_fahr=(temp_cel*(9/5)+32)
    print(f"{temp_cel}°C={temp_fahr}°F")
    
elif choix=="2":
    temp_fahr=float(input("Donner la température en Fahrenheit\n"))
    temp_cel=(temp_fahr-32)*(5/9)
    print(f"{temp_fahr}°F={temp_cel}°C")
    
else:
    print("Choix invalide")
