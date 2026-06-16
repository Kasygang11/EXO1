import random

nombre_secret = random.randint(1, 100)
tentatives = 0

print("=========================================")
print("=== BIENVENUE DANS GUESS THE NUMBER ===")
print("=========================================")

while True:
    # On entoure la saisie d'un bloc de sécurité
    try:
        essai = int(input("\nEntrez votre proposition : "))
    except ValueError:
        print("⚠️ Oups ! Veuillez entrer un nombre entier valide.")
        continue  # Cela relance la boucle sans compter de tentative

    tentatives += 1

    if essai < nombre_secret:
        print("❌ Trop petit !")
    elif essai > nombre_secret:
        print("❌ Trop grand !")
    else:
        print(f"🎉 Bravo ! Vous avez trouvé le nombre secret en {tentatives} tentatives.")
        break