import random

#affichage des nombres paires

entier_n = int(input("Nombre de valeur à entrer :  "))
if entier_n < 0:
    print("Erreur, entier < 0 .")
    entier_n = input("Nombre de valeur à entrer : ")

for i in range (entier_n):
    nombre = int(input("Entier ?  : "))
    while nombre % 2 !=  0:
        nombre = int(input("Entier ?  : "))
        if nombre % 2 == 0:
            print(f"{nombre} est paire")

#Nombre a trouver
alea = random.randint(1,30)
utilisateur = int(input("Devine à quel nombre je pense (entre 1 et 30): "))
while alea != utilisateur:
    if alea > utilisateur : 
        print("Plus grand")
    if alea < utilisateur :
        print("plus petit")

    utilisateur = int(input("Devine à quel nombre je pense (entre 1 et 30): "))

print("Trouvé !")

#Nombres d'éléments positifs, négatifs, et nuls

liste = [2, 0, -3, 7, 1, 0, -5]
compteur1 = 0
compteur2 = 0
compteur3 = 0
for element in liste:
    if element < 0:
        compteur1 += 1
    if element > 0:
        compteur2 += 1
    if element == 0:
        compteur3 += 1
print(liste)
print(f"Cette liste a {compteur1} valeurs négatif, {compteur2} valeurs positives, {compteur3} valeurs nulles")

#Fonction ReLU
def ReLU(n):
    if n >= 0:
        return n;
    return 0;

def afficheReLU(n):
    print(f"Valeur entree : {n}")
    print(f"Valeur ReLU : {n}")

#fonction principale

valeur = float(input("Donner la valeur d'un reel : "))
afficheReLU(valeur)


