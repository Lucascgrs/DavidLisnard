# Repères : méthode des calculs

Script : `verification/reperes/calculs/calculer.py`. Toutes les données sont des séries d'Eurostat téléchargées par
`verification/reperes/telecharger.py` (catalogue : `../sources.csv`). Aucune estimation : chaque chiffre est lu tel
quel dans la série. « Dernière année » : la plus récente où au moins 20 pays de l'UE ont une valeur. Les rangs ne
comptent que les pays de l'UE à 27 (pas la moyenne de l'UE).

## M1 — Retraités : revenu relatif et pauvreté par âge

- `ilc_pnp2` : revenu disponible médian (par unité de consommation) des 65 ans et plus, divisé par celui des moins
  de 65 ans. 1 = même niveau.
- `ilc_li02` : part des personnes sous 60 % du revenu médian (seuil de pauvreté européen), par âge, après
  transferts sociaux. Enquête SRCV ; l'année est celle de l'enquête (revenus de l'année précédente).

## M2 — Emploi

- `lfsi_emp_a` : personnes en emploi rapportées à la population de la tranche d'âge (55-64 ans, 15-64 ans), enquête
  sur les forces de travail.

## M3 — Dépenses publiques par fonction

- `gov_10a_exp`, toutes administrations publiques (S13), dépenses totales (TE), en % du PIB : protection sociale
  (GF10), enseignement (GF09), services culturels (GF0802).

## M4 — Pauvreté avant et après transferts sociaux

- `ilc_li10` : taux de pauvreté calculé sans les transferts sociaux (allocations, minima, aides au logement…), les
  pensions de retraite restant comptées comme revenus ; `ilc_li02` (ensemble) : après transferts. La différence
  mesure ce que les transferts sociaux hors retraites retirent de la pauvreté.

## M5 — Santé

- `hlth_sha11_hf` : dépenses courantes de santé par mode de financement. HF3 = paiements directs des ménages
  (« reste à charge ») en % des dépenses de santé ; TOT_HF en % du PIB.
- `hlth_rs_prs2` : médecins en exercice (PRACT, PHYS) pour 100 000 habitants.

## M6 — Élèves par enseignant

- `educ_uoe_perp04` : nombre d'élèves par enseignant (équivalent temps plein), primaire (ED1), premier cycle du
  secondaire, soit le collège (ED2), second cycle, soit le lycée (ED3).

## M7 — Prix de l'électricité des ménages

- `nrg_pc_204` : prix pour un ménage consommant de 2 500 à 4 999 kWh par an, toutes taxes comprises, en euros par
  kWh, par semestre.
