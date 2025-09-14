def grand(N):
    liste = []
    max = float('-inf')
    for i in range(N):
        valeur = int(input("Entrez une valeur: "))
        liste.append(valeur)
    for element in liste:
        if element > max:
            max = element
    return max
n_valeur = int(input("Combien de valeur? "))
print(f"Le plus grand parmi {n_valeur} entiers")
print("Le plus grand entier saisi est", grand(n_valeur))