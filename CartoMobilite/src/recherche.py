def rechercher_nom(stations, texte):
     resultats = []
     terme = texte.casefold()
     for station in stations:
        if terme in station["nom"].casefold():
            resultats.append(station)
     return resultats



def recherche_dichotomique(noms_tries, cible):
    gauche = 0
    droite = len(noms_tries) - 1
    cible_norm = cible.casefold()
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        nom = noms_tries[milieu].casefold()
        if nom == cible_norm:
            return milieu
        if nom < cible_norm:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1

# src/recherche.py
def recherche_lineaire_exacte(noms, cible):
    """Retourne l'indice de cible, ou -1.
     noms : liste de chaînes (ordre quelconque)
     cible : chaîne recherchée (égalité exacte)
     La comparaison ignore la casse.
     """
    cible_norm = cible.casefold()
    for i, nom in enumerate(noms):
         if nom.casefold() == cible_norm:
            return i
    return -1
# Temps : O(n) au pire (n noms).
# Mémoire auxiliaire : O(m), taille de la cible