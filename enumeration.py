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
 return list(range(len(lst)))


def generate_arrangements_without_repetition(indices, k):
    from itertools import permutations
    arrangements = list(permutations(indices, k))
    return arrangements

def delete_indice_from_word(word,indiceArray):
    wordList = list(word)
    # word=word.copy()
    print(wordList)
    print(indiceArray)
    wordDeleted = ''
    for w in range(len(wordList)):
           print(f"Checking index {w} in word")
           if w not in indiceArray:
                # print(f"Keeping index {wordList.index(w)} in word")
                wordDeleted += wordList[w]
            # wordList.remove(wordList[indice])
    return wordDeleted

# Exemple d'utilisation avec votre ensemble de lettres
if __name__ == "__main__":
    mot ="test"
    indices = get_indices(mot)
    tab=generate_arrangements_without_repetition(indices, 2)
    print(delete_indice_from_word(mot,tab[6]))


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
