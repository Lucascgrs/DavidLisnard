# Méthode des calculs — Mélenchon, thème 5, Décentralisation et collectivités

Résultats produits par `calculer.py` à partir de `brut/` (catalogue `sources.csv`), dans `resultats.csv`. Données
téléchargées le 20/11/2026.

## M1 — L'âge des maires (`DEC-01`)

- Entrée : `RNE-MAIRES` (répertoire national des élus : un maire par commune, date de naissance, catégorie
  socioprofessionnelle).
- Calculs : âge au 27 août 2026 (jour du débat) ; part des 60 ans ou plus ; part des retraités (catégories commençant
  par « Ancien » ou « Ancienne ») ; part des deux à la fois.

## M2 — Part des collectivités dans l'investissement et dans la dette publics (`DEC-02`)

- Entrées, reprises du dossier de David Lisnard (thème 5, mêmes fichiers, même empreinte) :
  `EUROSTAT-INVESTISSEMENT-SECTEURS` (FBCF par sous-secteur des administrations), `EUROSTAT-INVESTISSEMENT-DEFENSE`
  (FBCF de la fonction défense), `EUROSTAT-DETTE-LOCALE-TRIM` (dette trimestrielle par sous-secteur).
- Calcul : FBCF des administrations locales (S1313) / FBCF de l'ensemble (S13), 2023-2025 ; même rapport hors défense ;
  moyenne de l'UE ; dette des administrations locales / dette publique au dernier trimestre connu.
- Limite : le vœu cite un rapport de l'IGF (2023) qui n'a pas été téléchargé ; le périmètre de son « près de 60 % »
  (investissement civil, hors R&D ?) n'est pas connu.

