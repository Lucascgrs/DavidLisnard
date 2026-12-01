"""Mélenchon, thème 12 — affirmations relevées dans le corpus → affirmations.csv.

python -m verification melenchon registre 12
"""
from verification.commun.chemins import donnees_de
from verification.commun.registre import ecrire
from verification.commun.themes import intitule

THEME = intitule("12")
PROG, AEC = "90fffc92f061e353", "programme L'Avenir en commun (LFI, 2026)"
A = [
    dict(id="AGRI-01", type="mesure", id_corpus=PROG, date="2026", support=AEC, priorite=1,
         citation="Instaurer une agriculture relocalisée, diversifiée et écologique et créer 500 000 emplois agricoles",
         grandeur_testee="Emploi dans l'agriculture, la sylviculture et la pêche, 2000-2025 (Eurostat)",
         verifiable="partiellement"),
    dict(id="AGRI-02", id_corpus="complements:youtube:BWGz0_CCoe8:33", priorite=2,
         citation="dans la ruralité il ne reste plus que 400000 paysans. Il y en avait 7 millions à la libération.",
         autres_versions="« à la sortie de Deuxième Guerre mondiale, il y avait 7 millions de paysans en France. Il y en a aujourd'hui 400 000 et il y a 3 millions d'étudiants » (Berlin, 27/11/2026)",
         grandeur_testee="Agriculteurs exploitants en emploi (Insee), 1982 et 2019", verifiable="partiellement"),
]

if __name__ == "__main__":
    print(ecrire(donnees_de(__file__) / "affirmations.csv", THEME, A), "affirmations")
