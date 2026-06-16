import random

nombre_secret = random.randint(1, 100)
print("=========================================")
print("=== BIENVENUE DANS GUESS THE NUMBER ===")
print("=========================================")

while True:
    essai = int(input("\nEntrez votre proposition : "))
    if essai < nombre_secret:
        print("❌ Trop petit !")
    elif essai > nombre_secret:
        print("❌ Trop grand !")
    else:
        print("🎉 Bravo ! Vous avez trouvé le nombre secret.")
        break