# Résultats clés (matière de la note de 2 pages)

## Q1
- Chaque sinistre augmente l'intensité de α, puis cet effet s'éteint à la vitesse β.
- α/β est le nombre moyen de sinistres déclenchés directement par un sinistre.
- Si α/β < 1, l'intensité moyenne tend vers µβ/(β−α) ; sinon elle diverge.
- Pour µ = β = 1, T = 1000, on attend E[N_T] = 1998 ; 4980 ; 9910 ; 19620
  pour α = 0,5 ; 0,8 ; 0,9 ; 0,95. Ces valeurs serviront à contrôler les simulateurs (Q2, Q3).

## Q2
- Ogata : on propose des candidats avec un majorant constant Λ*, on garde chacun avec probabilité λ/Λ*.
  Méthode exacte en loi, sans pas de temps.
- La mise à jour exponentielle de λ donne un coût constant par candidat.
- E[N_T] retrouvé pour T = 100 (2000 trajectoires, IC à 95 %) :
  α = 0,5 : 198,3 ± 1,2 (théorie 198,0) ; α = 0,95 : 1618 ± 28 (théorie 1623).
- m(t) de la Q1 confirmée par simulation (α = 0,8 ; 10 000 trajectoires) : 20 IC sur 20.
- Part de candidats gardés pour T = 100 : 84 % (α = 0,5) à 95 % (α = 0,95).
