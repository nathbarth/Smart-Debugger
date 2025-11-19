# script_cible.py
# Ce script contient une erreur volontaire pour tester notre agent

def division(a, b):
    return a / b

print("Début du script cible")

# Erreur volontaire : division par zéro
resultat = division(10, 0)

print("Résultat :", resultat)
