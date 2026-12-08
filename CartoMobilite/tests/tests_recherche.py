from catalogue import *
from src.recherche import *

stations = charger_stations("../data/stations.csv")
assert [s["id"] for s in rechercher_nom(stations, "parc")] == ["S04"]
print("TEST04 : cas nominal OK")
assert [s["id"] for s in rechercher_nom(stations, "gaRe")] == ["S01"]
print("TEST04 : insensibilité à la casse OK")
assert rechercher_nom(stations, "xyz") == []
print("TEST04 : recherche d'un élément non compris OK\n")

noms = ["Campus", "Gare", "Parc"]
assert recherche_lineaire_exacte(noms, "Campus") == 0
print("TEST05 : recherche linéaire, élément en première position OK")
assert recherche_lineaire_exacte(noms, "Parc") == 2
print("TEST05 : recherche linéaire, élément en dernière position OK")
assert recherche_lineaire_exacte(noms, "gare") == 1
print("TEST05 : recherche linéaire, élément trouvé malgré la casse OK")
assert recherche_lineaire_exacte(noms, "Zoo") == -1
print("TEST05 : recherche linéaire, élément absent (-1) OK")
assert recherche_lineaire_exacte([], "Gare") == -1
print("TEST05 : recherche linéaire, liste vide (-1) OK")
assert noms == ["Campus", "Gare", "Parc"]
print("TEST05 : la liste d'origine n'est pas modifiée OK")