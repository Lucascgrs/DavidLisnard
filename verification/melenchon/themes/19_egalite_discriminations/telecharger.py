"""Mélenchon, thème 19 — Égalité femmes-hommes et discriminations : téléchargement des sources brutes.

python -m verification melenchon telecharger 19        (ajouter --forcer pour tout retélécharger)
"""
import sys

from verification.commun.chemins import donnees_de
from verification.commun.sources import Source, executer

ICI = donnees_de(__file__)
BRUT, CATALOGUE = ICI / "brut", ICI / "sources.csv"

SOURCES = [
    Source("INSEE-FOCUS-ECARTS-SALAIRE-2024", "Insee", "Insee Focus : écarts de salaire entre femmes et hommes en 2024 "
           "(secteur privé)", "A", "https://www.insee.fr/fr/statistiques/8743657", "insee/focus_ecarts_salaire_2024.html",
           ["EGAL-01"], licence="Licence ouverte Etalab 2.0", date_publication="2026-02"),
    Source("ILGA-RAINBOW-MAP-2017", "ILGA-Europe (association), copie publiée par l'Inter-LGBT",
           "Rainbow Europe Map, mai 2017 (classement des pays)", "D",
           "https://www.inter-lgbt.org/wp-content/uploads/2018/02/rainbow_europe_map_2017.pdf",
           "ilga/rainbow_europe_map_2017.pdf", ["EGAL-02"], outil="curl", date_publication="2017-05"),
    Source("ILGA-RAINBOW-MAP-2026", "ILGA-Europe (association)", "Rainbow Map 2026 (classement et commentaires par pays)",
           "D", "https://www.ilga-europe.org/report/rainbow-map-2026/", "ilga/rainbow_map_2026.html", ["EGAL-02"],
           outil="curl", date_publication="2026-05"),
    Source("EUROSTAT-TEMPS-PARTIEL", "Eurostat (enquête sur les forces de travail)",
           "Emploi à temps partiel par sexe, 15-64 ans, France (lfsa_epgaed)", "A",
           "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_epgaed",
           "eurostat/lfsa_epgaed_fr_temps_partiel.json", ["EGAL-03"], licence="CC BY 4.0",
           params={"geo": "FR", "age": "Y15-64", "isced11": "TOTAL", "worktime": ["PT", "TOTAL"], "sex": ["T", "M", "F"],
                   "sinceTimePeriod": "2015"}),
    Source("EUROSTAT-NAISSANCES-HORS-MARIAGE", "Eurostat (données de l'Insee)", "Part des naissances hors mariage, France (demo_find)",
           "A", "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_find",
           "eurostat/demo_find_fr_hors_mariage.json", ["EGAL-04"], licence="CC BY 4.0",
           params={"geo": "FR", "indic_de": "NMARPCT"}),
]

if __name__ == "__main__":
    executer(SOURCES, BRUT, CATALOGUE, forcer="--forcer" in sys.argv)
