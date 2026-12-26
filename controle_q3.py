"""Contrôle renforcé de la question 3 pour alpha/beta = 0.95 (environ 1 min sur 6 coeurs).

4800 trajectoires par méthode au lieu de 400, réparties sur plusieurs processus.
Lancer depuis la racine du dépôt : python controle_q3.py
"""
import json
from multiprocessing import Pool

import numpy as np
from scipy.stats import ks_2samp

# On reprend les fonctions du notebook, pour tester exactement le même code
for cellule in json.load(open("projet_hawkes.ipynb", encoding="utf-8"))["cells"]:
    source = "".join(cellule["source"])
    if source.startswith(("def simuler_", "def m_theorique")):
        exec(source)

MU, ALPHA, BETA, T = 1, 0.95, 1, 1000


def bloc(args):
    """N_T pour 200 trajectoires, avec une graine propre à chaque bloc."""
    methode, graine = args
    rng = np.random.default_rng([graine, methode])
    if methode == 0:
        return [len(simuler_ogata(T, MU, ALPHA, BETA, rng)[0]) for _ in range(200)]
    return [len(simuler_dassios_zhao(T, MU, ALPHA, BETA, rng)) for _ in range(200)]


if __name__ == "__main__":
    with Pool(6) as pool:
        ogata = np.concatenate(pool.map(bloc, [(0, 5000 + g) for g in range(24)], chunksize=1))
        dz = np.concatenate(pool.map(bloc, [(1, 5000 + g) for g in range(24)], chunksize=1))
    print(f"E[N_T] théorique : {esperance_N(T, MU, ALPHA, BETA):.0f}")
    for nom, x in [("Ogata", ogata), ("Dassios-Zhao", dz)]:
        print(f"{nom:13s}: {x.mean():.0f} ± {1.96 * x.std(ddof=1) / np.sqrt(len(x)):.0f}"
              f"   écart-type {x.std(ddof=1):.0f}")
    print(f"p-valeur KS : {ks_2samp(ogata, dz).pvalue:.2f}")
