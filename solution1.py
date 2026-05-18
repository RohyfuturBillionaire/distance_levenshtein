from itertools import permutations

def distance_levenshtein(mot1, mot2):
    """Calcule la distance de Levenshtein entre deux mots.
    
    La distance est le nombre minimum d'éditions (insertions, suppressions, 
    substitutions) nécessaires pour transformer mot1 en mot2.
    """
    
    len1 = len(mot1)
    len2 = len(mot2)
    
    # Créer une matrice (len1+1) x (len2+1)
    matrice = [[0] * (len2 + 1) for _ in range(len1 + 1)]
    
    # Initialiser la première ligne et colonne
    for i in range(len1 + 1):
        matrice[i][0] = i
    for j in range(len2 + 1):
        matrice[0][j] = j
    
    # Remplir la matrice
    for i in range(1, len1 + 1):
        for j in range(1, len2 + 1):
            if mot1[i - 1] == mot2[j - 1]:
                matrice[i][j] = matrice[i - 1][j - 1]
            else:
                matrice[i][j] = 1 + min(
                    matrice[i - 1][j],      # Suppression
                    matrice[i][j - 1],      # Insertion
                    matrice[i - 1][j - 1]   # Substitution
                )
    
    return matrice[len1][len2]


# def get_all_lev_less_than(mot, max_distance):
# 	wordtab= enumere_toutes_les_possibilites("abdefghijklmnoprsttyz", max_length= len(mot) + max_distance)
# 	outputTab=[]
# 	for word in wordtab:
# 		if distance_levenshtein(mot, word) <= max_distance:
# 			outputTab.append(word)
# 	return outputTab

def get_all_lev_less_than(mot, k):
    alphabet = {"a", "b", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "r", "s", "t", "v", "y", "z"}
    # return [word for word in enumere_toutes_les_possibilites(alphabet, max_length= len(mot) + k, targetWord=mot, k=k) if distance_levenshtein(mot, word) <= k]
    return enumere_toutes_les_possibilites(alphabet, max_length= len(mot) + k, targetWord=mot, max_distance=k)

def enumere_toutes_les_possibilites(lettres, max_length=None,targetWord=None, max_distance=None):
    """Enumere toutes les suites de lettres possibles a partir d'un stock.

    `lettres` peut etre une chaine, une liste/tuple, ou un dictionnaire
    du type {"a": 2, "b": 1}.
    
    `max_length` est la longueur maximale des mots à générer (optionnel).
    Si None, génère jusqu'à la longueur totale de l'alphabet.

    La fonction retourne toutes les suites non vides, sans reutiliser une
    lettre plus de fois que son nombre disponible.
    """

    if isinstance(lettres, dict):
        alphabet = []
        for lettre, nombre in lettres.items():
            alphabet.extend([lettre] * nombre)
    else:
        alphabet = list(lettres)

    # Déterminer la taille maximale
    if max_length is None:
        max_length = len(alphabet)
    else:
        max_length = min(max_length, len(alphabet))

    possibilites = set()

    for taille in range(1, max_length + 1):
        for mot in permutations(alphabet, taille):
            w="".join(mot)
            if distance_levenshtein(targetWord,w) <= max_distance:
                print(w)
                possibilites.add(w)

    return sorted(possibilites)


if __name__ == "__main__":
    alphabet = {"a", "b", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "r", "s", "t", "v", "y", "z"}
    # Génère tous les mots de longueur max 5
    # print(enumere_toutes_les_possibilites(alphabet, max_length=5)[0:10])
    print(get_all_lev_less_than("vato", 2))
    



# if __name__ == "__main__":
#     # Exemples d'utilisation
#     print(distance_levenshtein("kitten", "sitting"))      # 3
#     print(distance_levenshtein("saturday", "sunday"))     # 3
#     print(distance_levenshtein("abc", "abc"))             # 0
#     print(distance_levenshtein("", "abc"))                # 3
#     print(distance_levenshtein("abc", ""))                # 3