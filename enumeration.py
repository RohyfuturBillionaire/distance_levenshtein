ls=list()
def arrangement_avec_repetition(n, p):
    return n ** p


def generate_arrangements_with_repetition(letters, k):
    from itertools import product
    
    # Convertir en chaîne si c'est une liste
    if isinstance(letters, list):
        letters = ''.join(letters)
    
    # Utiliser itertools.product pour générer tous les arrangements avec répétition
    arrangements = [''.join(combo) for combo in product(letters, repeat=k)]
    
    return arrangements


def get_indices(lst):
    """
    Retourne la liste de tous les indices d'une liste.
    
    Args:
        lst: La liste dont on veut les indices
    
    Returns:
        Une liste contenant tous les indices
    
    Exemple:
        >>> get_indices(['a', 'b', 'c'])
        [0, 1, 2]
    """
    return list(range(len(lst)))


def generate_arrangements_without_repetition(indices):
    from itertools import permutations
    
    # Générer toutes les permutations (arrangements sans répétition)
    arrangements = list(permutations(indices))
    
    return arrangements


# Exemple d'utilisation avec votre ensemble de lettres
if __name__ == "__main__":
    mot ="test"
    print(generate_arrangements_without_repetition(mot))
    
#     # Votre ensemble de lettres
#     lettres = "abdefghijklmnoprsttyz"
    
#     # Générer les arrangements de longueur 2
#     arrangements_k2 = generate_arrangements_with_repetition(lettres, 2)
#     print(f"Nombre d'arrangements de longueur 2: {len(arrangements_k2)}")
#     print(f"Premiers arrangements: {arrangements_k2[:440]}")
    
#     # Générer les arrangements de longueur 3
#     # arrangements_k3 = generate_arrangements_with_repetition(lettres, 3)
#     # print(f"\nNombre d'arrangements de longueur 3: {len(arrangements_k3)}")
#     # print(f"Premiers arrangements: {arrangements_k3[:9260]}")
