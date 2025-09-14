def Ordre(A,B):
    if A > B:
        return A +  B
    else:
        return B + A
print(Ordre(1, 5))
print()
def Somme(A,B):
    somme = 0
    new = Ordre(A, B)
    for i in range(A, B+1):
        somme += i
    return somme 
resultat = Somme(10, 30)
print(resultat)