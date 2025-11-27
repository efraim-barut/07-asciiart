"""programme d'encodage de chaines de caracteres"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)"""
    # votre code ici
    if len(s) == 0:
        return []
    result = []
    current_char = s[0]
    count = 1

    for c in s[1:]:
        if c == current_char:
            count += 1
        else:
            result.append((current_char,count))
            current_char = c
            count = 1

    result.append((current_char, count))

    return result


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns: list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici    # cas de base
    if len(s) == 0:
        return []
    # recherche nombre de caractères identiques au premier
    first = s[0]
    n = 1
    while n < len(s) and s[n] == first:
        n += 1
    # appel récursif
    return [(first, n)] + artcode_r(s[n:])
    #### Fonction principale

def main():
    """fonction principale"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
