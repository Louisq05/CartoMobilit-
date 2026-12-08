# tests de base :
from src.recherche import (recherche_lineaire_exacte, recherche_dichotomique)
from src.mesures import temps_par_appel
for n in [100, 1000, 10000]:
    noms = [f"Station_{i:05d}" for i in range(n)]
    cible = noms[-1]
    t1 = temps_par_appel(
        lambda: recherche_lineaire_exacte(noms, cible))
    t2 = temps_par_appel(
        lambda: recherche_dichotomique(noms, cible))
    print(n, round(t1 * 1e6, 2), round(t2 * 1e6, 2))
