"""Mélenchon, thème 5 — affirmations relevées dans le corpus → affirmations.csv.

python -m verification melenchon registre 5
"""
from verification.commun.chemins import donnees_de
from verification.commun.registre import ecrire
from verification.commun.themes import intitule

THEME = intitule("05")
A = [
    dict(id="DEC-01", id_corpus="prises-de-parole-melenchon:youtube:KClFp_-Wh-w:140", priorite=2,
         citation="80% des maires ont la soixantaine et plus et sont partis en retraite.",
         grandeur_testee="Âge et catégorie socioprofessionnelle des maires (répertoire national des élus, novembre 2026)"),
    dict(id="DEC-02", id_corpus="complements:flux:3974b702baf6565a", priorite=1,
         support="vœu type du réseau des élus insoumis contre le budget 2027 (site de la France insoumise)",
         citation="Considérant que les collectivités territoriales, qui assurent près de 60 % de l’investissement public 9 , dont les deux tiers par le bloc communal, ne représentent pourtant qu’environ 7,6 % de la dette publique, selon l’Insee 10 ;",
         autres_versions="Le vœu cite en note un rapport de l'IGF d'octobre 2023 pour les 60 % et l'Insee (dette au 2e trimestre 2026) pour les 7,6 %",
         grandeur_testee="Part des administrations locales dans l'investissement public (FBCF) et dans la dette publique (Eurostat)"),
]

if __name__ == "__main__":
    print(ecrire(donnees_de(__file__) / "affirmations.csv", THEME, A), "affirmations")
