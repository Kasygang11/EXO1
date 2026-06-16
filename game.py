import random

nombre_secret = random.randint(1, 100)
tentatives = 0  # On commence à 0

print("=========================================")
print("=== BIENVENUE DANS GUESS THE NUMBER ===")
print("=========================================")

while True:
    essai = int(input("\nEntrez votre proposition : "))
    tentatives += 1  # On ajoute 1 à chaque essai

    if essai < nombre_secret:
        print("❌ Trop petit !")
    elif essai > nombre_secret:
        print("❌ Trop grand !")
    else:
        print(f"🎉 Bravo ! Vous avez trouvé le nombre secret en {tentatives} tentatives.")
        break