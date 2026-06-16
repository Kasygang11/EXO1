import random

nombre_secret = random.randint(1, 100)
tentatives = 0
limite_essais = 10  # Limite fixée à 10

print("=========================================")
print("=== BIENVENUE DANS GUESS THE NUMBER ===")
print("=========================================")
print(f"Attention, vous avez un maximum de {limite_essais} essais !")

while tentatives < limite_essais:
    try:
        essai = int(input("\nEntrez votre proposition : "))
    except ValueError:
        print("⚠️ Oups ! Veuillez entrer un nombre entier valide.")
        continue

    tentatives += 1

    if essai < nombre_secret:
        print("❌ Trop petit !")
    elif essai > nombre_secret:
        print("❌ Trop grand !")
    else:
        print(f"🎉 Bravo ! Vous avez trouvé le nombre secret en {tentatives} tentatives.")
        break