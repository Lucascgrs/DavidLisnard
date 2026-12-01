# Méthode des calculs — Mélenchon, thème 19, Égalité femmes-hommes et discriminations

Résultats produits par `calculer.py` à partir de `brut/` (catalogue `sources.csv`), dans `resultats.csv`. Les
chiffres lus dans les documents sont dans `LUS`, avec la phrase exacte vérifiée. Données téléchargées le 20/11/2026.

## M1 — L'écart de salaire (`EGAL-01`)

- Entrée : `INSEE-FOCUS-ECARTS-SALAIRE-2024` (secteur privé, 2024 : revenu salarial −21,8 %, salaire en équivalent
  temps plein −14,0 %). Aucun calcul.

## M2 — Le classement LGBTI (`EGAL-02`)

- Entrées : `ILGA-RAINBOW-MAP-2017` (ordre des pays sur la carte de mai 2017 : Malte, Norvège, Royaume-Uni, Belgique,
  France…) ; `ILGA-RAINBOW-MAP-2026` (« France retains 15th place »). ILGA-Europe est une association (niveau D) : son
  classement est repris tel quel.

## M3 — « 80 % des salariés à temps partiel sont des femmes » (`EGAL-03`)

- Entrée : `EUROSTAT-TEMPS-PARTIEL` (emploi à temps partiel par sexe, 15-64 ans, enquête Emploi, en milliers).
- Calcul : femmes à temps partiel / ensemble des personnes à temps partiel, 2015, 2024, 2025.
- Limite : la série couvre toutes les personnes en emploi (salariés et non-salariés), pas seulement les salariés.

## M4 — « Un enfant sur dix hors mariage » en 1958, « 60 % » aujourd'hui (`EGAL-04`)

- Entrée : `EUROSTAT-NAISSANCES-HORS-MARIAGE` (part des naissances hors mariage, France ; série disponible depuis 1998).
- Calcul : lecture directe. La baisse de 65,2 % à 58,5 % entre 2022 et 2023 est trop brutale pour être un mouvement
  réel : c'est probablement une rupture de série, non documentée dans les fichiers téléchargés.
- Limite : 1958 n'est pas dans la série ; « un sur dix » n'est pas vérifié ici.
