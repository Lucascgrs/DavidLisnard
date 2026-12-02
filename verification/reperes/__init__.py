"""Repères : des chiffres publics qui répondent aux questions et aux critiques des commentaires, même quand David
Lisnard n'en a pas parlé (demande du 2026-12-01). Ce ne sont pas des affirmations à vérifier : pas de citation ni de
verdict, mais la même rigueur que les thèmes (fichiers bruts tracés dans sources.csv, calculs refaits à partir de
brut/, méthode, analyse).

    python -m verification reperes telecharger   télécharge les fichiers bruts (donnees/verification/reperes/brut/)
    python -m verification reperes calculer      calculs/resultats.csv et calculs/graphiques/

Scripts ici ; données dans donnees/verification/reperes/ : reperes.csv (la liste, écrite par reperes.py), sources.csv,
brut/, calculs/ (METHODE.md, resultats.csv, graphiques/) et analyse.md (une section « ## REP-… » par repère, avec
les chiffres que reprend l'onglet « Réponses » du site de modération : moderation/argumentaire.py les y contrôle).
"""
from verification.commun.chemins import DONNEES

DOSSIER = DONNEES / "reperes"
BRUT = DOSSIER / "brut"
CATALOGUE = DOSSIER / "sources.csv"
CALCULS = DOSSIER / "calculs"
GRAPHIQUES = CALCULS / "graphiques"
