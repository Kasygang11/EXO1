import random

# Génération du nombre aléatoire entre 1 et 100
nombre_secret = random.randint(1, 100)
print("J'ai choisi un nombre entre 1 et 100. À vous de deviner !")

# Boucle principale du jeu
while True:
    essai = int(input("Entrez votre proposition : "))
    if essai < nombre_secret:
        print("Trop petit !")
    elif essai > nombre_secret:
        print("Trop grand !")
    else:
        print("Bravo ! Vous avez trouvé.")
        break