
print("Donner un mot ou une phrase")
texte=str(input())
longueur=len(texte)
print(f"La longueur du texte saisi est {longueur}")

maj=texte.upper()
print(f"La version du texte en majuscule est : {maj}")

min=texte.lower()
print(f"La version du texte en minuscule est : {min}")

texte_inverse=texte[::-1]
print(f"La version du texte inversé est : {texte_inverse}")

if texte==texte_inverse:
    print("Le texte saisi est un palindrome")