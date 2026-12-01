# Économie, travail et entreprises : analyse et verdicts

**En bref.** Les grandes lignes du diagnostic sont confirmées :

- un déficit commercial durable ;
- une industrie manufacturière réduite à 10 % du PIB, la 5e plus faible de l'UE ;
- une productivité française qui stagne ;
- un chômage des jeunes près de trois fois plus élevé qu'en Allemagne.

Mais deux chiffres sont faux ou mal étiquetés. La productivité américaine n'a pas augmenté de 22 % depuis 2010 mais
de 14 %, et l'Europe de 9 %, pas de 5 %. C'est la France qui est à 6 %. Ses chiffres de recherche sont ceux de la R&D
totale, pas de la « recherche publique ». Sur la seule recherche publique, la France dépense un peu plus que les
États-Unis.

Nouveau en novembre 2026 : il décrit exactement le recul de l'activité en 2026 (−0,2 %, 0, −0,2 %). Il a
tort de dire que la France « vient de passer derrière l'Espagne » pour l'industrie : c'est le cas depuis au moins 2000.

| Verdict | Nombre | Affirmations |
| --- | --- | --- |
| Exact | 2 | ECO-04, 06 |
| Plutôt exact | 2 | ECO-01, 02 |
| Trompeur | 2 | ECO-05, 07 |
| Faux | 1 | ECO-03 |

Chiffres : `calculs/resultats.csv`. Méthode : `calculs/METHODE.md`. Fichiers : `brut/`, `sources.csv`. Données du
14/11/2026 (ECO-06 et 07 : 01/12/2026).

![Productivité horaire depuis 2010](calculs/graphiques/productivite_2010_2024.png)

---

## ECO-01 — « Le déficit commercial fut d'environ 80 milliards d'euros en 2024 » (avril 2026)

**Verdict : plutôt exact.** Confiance : moyenne (trois sources, trois définitions).

- En 2024, le solde des échanges de biens est de −103 Md€ selon les données douanières d'Eurostat (importations
  coût, assurance et fret compris) et de −55 Md€ selon les comptes nationaux. Le chiffre des douanes françaises, que
  reprend la presse, se situe entre les deux, autour de −80 Md€. [M1]
- Ses autres chiffres suivent l'évolution réelle : le record de 2022 (« 114 milliards en un an » à mi-2022 ; −193 Md€
  sur l'année selon Eurostat) et le « structurel à 100 milliards » en 2023-2024.
- Depuis 2023, le déficit se réduit, surtout grâce à la baisse de la facture énergétique. En biens et services, il
  n'est plus que de −11 à −14 Md€ en 2024-2025 : les services sont excédentaires.

## ECO-02 — « En part du PIB, la France est l'un des pays devenus les moins industrialisés d'Europe : 10,6 %, contre 16 % pour l'Italie et 13,6 % pour l'Espagne » (avril 2026)

**Verdict : plutôt exact.** Confiance : forte.

- En 2024, l'industrie manufacturière représente 10,2 % du PIB en France (11,4 % de la valeur ajoutée). Ses « 10,3 % »
  et « 10,6 % » sont exacts à quelques dixièmes près. La France est la 5e moins industrialisée de l'UE, après le
  Luxembourg, Chypre, Malte et la Grèce. En 2000, l'industrie représentait 16 % de sa valeur ajoutée. [M2]
- Les comparaisons sont moins rigoureuses. L'Italie est à 15,0 % du PIB, il dit 16 %. L'Allemagne est à 18,1 %, il
  dit 19 %. L'Espagne est à 10,8 %, presque comme la France, et non à 13,6 %. Il semble mélanger la part du PIB, la
  part de la valeur ajoutée et l'industrie au sens large (énergie et mines comprises).

## ECO-03 — « De 2010 à 2023, la productivité du travail a progressé de 22 % aux États-Unis et de 5 % en Europe » (Livre noir, 09/2026)

**Verdict : faux sur les chiffres ; le décrochage est réel.** Confiance : forte.

- Selon l'OCDE, le PIB par heure travaillée a augmenté de 14,1 % aux États-Unis, 9,1 % dans la zone euro, 11,8 % en
  Allemagne et 5,8 % en France de 2010 à 2023. Il majore les États-Unis de moitié et minore l'Europe de moitié. Son
  « 5 % » est en fait celui de la France. [M3]
- Sa version tirée du rapport Draghi (« 98 % du niveau américain en 1995, 82 % en 2019 ») n'est pas reproduite par
  les séries actuelles de l'OCDE en parités courantes (88 % en 1995, 90 % en 2019, 87 % en 2023). L'écart vient des
  méthodes de comparaison des niveaux. La divergence depuis 2019 est bien réelle.
- Conclusion : le décrochage de productivité existe, surtout pour la France depuis 2019. Mais les chiffres qu'il
  avance ne sont pas les bons.

## ECO-04 — « Le chômage des 15-24 ans atteint 18,8 %, contre 6,7 % en Allemagne et moins de 15 % en moyenne dans la zone euro » (29/01/2026)

**Verdict : exact.** Confiance : forte.

- En 2024 (dernière année connue en janvier 2026) : France 18,8 %, Allemagne 6,6 %, zone euro 14,7 %. En 2025, le
  chômage des jeunes a encore augmenté en France (19,8 %). [M4]
- « 8,1 % de chômage au 1er trimestre 2026 (Insee) » : Eurostat publie 8,2 % pour le même trimestre. C'est cohérent.

## ECO-05 — « La recherche publique : la France y consacre 2,2 % du PIB contre 3,1 % en Allemagne et 3,5 % aux États-Unis » (15/05/2026)

**Verdict : trompeur.** Confiance : forte.

- Les chiffres sont exacts, mais pour la R&D **totale** (entreprises comprises) : 2,17 % en France, 3,10 % en
  Allemagne et 3,42 % aux États-Unis en 2023. [M5]
- La recherche **publique** (État et universités) représente 0,70 % du PIB en France, 0,90 % en Allemagne et 0,65 %
  aux États-Unis. Le retard français vient de la R&D des **entreprises** (1,43 % contre 2,66 % aux États-Unis), pas
  de la recherche publique.
- Son argument de fond (la France investit moins dans la recherche) est juste, mais le diagnostic est mal placé, ce
  qui change les remèdes.

## ECO-06 — « Une activité en réalité en récession, moins 0,2 au premier trimestre, 0 au deuxième trimestre, moins 0 au troisième trimestre. Donc on produit moins » (02/11/2026)

**Verdict : exact.** Confiance : forte. [M6]

- Le PIB français a reculé de 0,2 % au 1er trimestre 2026, stagné (0,0 %) au 2e et reculé de 0,2 % au 3e (Eurostat,
  données de l'Insee). Sur les trois trimestres, l'activité a baissé de 0,4 %.
- Le « moins 0 » du 3e trimestre est une erreur de la transcription automatique ; le chiffre publié fin octobre est
  −0,2 %.
- Nuance : au sens strict (deux trimestres de baisse consécutifs), il n'y a pas eu de récession « technique », le 2e
  trimestre étant à zéro. Mais trois trimestres sans croissance, dont deux de recul, justifient de dire qu'on « produit
  moins ».

![Croissance du PIB français, trimestre par trimestre](calculs/graphiques/pib_trimestriel_2023_2026.png)

## ECO-07 — « On vient de passer derrière l'Espagne en industrie manufacturière » (15/11/2026, vidéo « Hibernatus »)

**Verdict : trompeur.** Confiance : forte. [M7]

- La France est bien derrière l'Espagne pour le poids de l'industrie manufacturière : 11,2 % de la valeur ajoutée en
  2025, contre 11,7 % en Espagne.
- Mais ce n'est pas nouveau : la part française est inférieure à la part espagnole chaque année depuis 2000 (16,1 %
  contre 17,9 % en 2000). Aucune année de la série ne la place devant.
- En volume de production, la France reste loin devant : 299 Md€ de valeur ajoutée manufacturière en 2025, contre
  179 Md€ pour l'Espagne (1,67 fois plus).
- Conclusion : le constat de désindustrialisation est juste, mais « on vient de passer derrière » présente comme un
  événement récent une situation qui dure depuis au moins vingt-cinq ans.

![Poids de l'industrie manufacturière dans l'économie](calculs/graphiques/industrie_manufacturiere_4_pays.png)

