import random

nombre_secret = random.randint(1, 100)
tentatives = 0
limite_essais = 10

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

# Message si le joueur a épuisé ses chances sans trouver
if tentatives >= limite_essais and essai != nombre_secret:
    print(f"\n💀 Dommage ! Vous avez atteint la limite. Le nombre secret était {nombre_secret}.")


    #dans branch2 premier commentaire
    #dans branch2 deuxième commentaire
    #dans branch2 troisième commentaire
    #dans branch2  quatrièmecommentaire