# Modélisation de sinistres par processus de Hawkes

Projet de Techniques Numériques, M2 Actuariat, ISFA (sujet 2).
Rendu : rapport PDF de 15 pages maximum et code Python, avant le 10 janvier 2027, 23h.

## Organisation

| Chemin | Contenu |
|---|---|
| `projet_hawkes.ipynb` | tout le travail : une section par question, dans l'ordre de l'énoncé |
| `controle_q3.py` | contrôle renforcé de la Q3 pour α/β = 0,95 (environ 1 min 20) |
| `figures/` | figures du rapport, produites par le notebook |
| `rapport/notes.md` | résultats clés de chaque question, matière de la note de 2 pages |
| `Projets/danish.csv` | données Danish fire insurance |
| `Projets/*.pdf` | énoncé et articles (en local seulement, ignorés par git) |

## Lancer le code

    pip install -r requirements.txt
    jupyter notebook projet_hawkes.ipynb

Le notebook doit s'exécuter de haut en bas depuis la racine du dépôt.

## Avancement

- [x] Q1 : interprétation, m(t), E[N_T], stabilité (à relire par le groupe)
- [x] Q2 : simulation d'Ogata (à relire par le groupe)
- [x] Q3 : simulation de Dassios-Zhao et comparaison des lois (à relire par le groupe)
- [ ] Q4 : maximum de vraisemblance
- [ ] Q5 : données Danish et test du changement de temps
- [ ] Évaluation 1 : temps de calcul
- [ ] Évaluation 2 : charge annuelle (demande les 20 000 points de la diffusion du TP 4)
- [ ] Évaluation 3 : VaR 99,5 % et TVaR, Hawkes contre Poisson
- [ ] Rapport et note synthétique
