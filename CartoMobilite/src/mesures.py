from src.recherche import *
from timeit import repeat
def temps_par_appel(action, repetitions=1000):
    if repetitions <= 0:
      raise ValueError("repetitions doit être > 0")
    series = repeat(action, number=repetitions,repeat=3)
    return min(series) / repetitions