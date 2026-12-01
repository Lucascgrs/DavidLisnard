"""Mélenchon, thème 19 — affirmations relevées dans le corpus → affirmations.csv.

python -m verification melenchon registre 19
"""
from verification.commun.chemins import donnees_de
from verification.commun.registre import ecrire
from verification.commun.themes import intitule

THEME = intitule("19")
PROG, AEC = "90fffc92f061e353", "programme L'Avenir en commun (LFI, 2026)"
A = [
    dict(id="EGAL-01", id_corpus=PROG, date="2026", support=AEC, priorite=1,
         citation="Les femmes gagnent en moyenne 22 % de moins que les hommes",
         autres_versions="la suite de la phrase, « et constituent 70 % des travailleurs pauvres », n'a pas été vérifiée",
         grandeur_testee="Écart de revenu salarial moyen entre femmes et hommes, secteur privé, 2024 (Insee)"),
    dict(id="EGAL-02", id_corpus=PROG, date="2026", support=AEC, priorite=2,
         citation="Placé au cinquième rang des États européens pour les droits LGBTI en 2017, notre pays a dégringolé à "
                  "la quinzième place",
         grandeur_testee="Rang de la France dans la carte des droits LGBTI d'ILGA-Europe, 2017 et 2026"),
    dict(id="EGAL-03", id_corpus="complements:youtube:BWGz0_CCoe8:81", priorite=2,
         citation="80 % des salariés à temps partiel, ce sont des femmes.",
         grandeur_testee="Part des femmes parmi les personnes en emploi à temps partiel, 15-64 ans (Eurostat, enquête Emploi)"),
    dict(id="EGAL-04", id_corpus="complements:youtube:abNC9fWHpyE:6", priorite=3,
         citation="On passe de un gamin sur dix hors mariage à 60% du contraire aujourd'hui.",
         autres_versions="« à l'époque [en 1958] 1/10 naissait hors mariage […] maintenant nous sommes à une majorité d'enfants qui naissent hors mariage » (Sciences Po, 20/11/2026)",
         grandeur_testee="Part des naissances hors mariage, France (Eurostat, depuis 1998)", verifiable="partiellement"),
]

if __name__ == "__main__":
    print(ecrire(donnees_de(__file__) / "affirmations.csv", THEME, A), "affirmations")
