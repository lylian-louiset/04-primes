"""
Ce module affiche les nombres premiers de 0 à 99.
"""
from math import sqrt

#### Fonction secondaire


def isprime(p):
    """Détermine si un entier p est un nombre premier.

    Args:
        p (int): Nombre entier à tester.

    Returns:
        bool: True si p est premier, False sinon.
    """""
    if p < 2:
        return False
    for i in range(2, int(sqrt(p)) + 1):
        if p % i == 0:
            return False
    return True

#### Fonction principale


def main():
    """
    Fonction principale qui affiche les nombres premiers
    de 0 à 99 séparés par des virgules.
    """
    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()  # Pour passer à la ligne à la fin


if __name__ == "__main__":
    main()
