"""Mélenchon, thème 12 — Agriculture : calculs à partir de brut/.

python -m verification melenchon calculer 12   → calculs/resultats.csv
"""
from verification.commun import lecture as L
from verification.commun.calculs import Calculs

LUS = {
    "exploitants_2019": ("insee/focus_212_agriculteurs.html", "En 2019, en France, environ 400 000 personnes en emploi au sens "
                         "du Bureau international du travail (BIT) sont, dans leur emploi principal, agriculteurs exploitants",
                         400000),
    "exploitants_1982": ("insee/focus_212_agriculteurs.html", "En 1982, on comptait 1,6 million d'agriculteurs, soit 7,1 % de "
                         "l'emploi total", 1600000),
    "ouvriers_2019": ("insee/focus_212_agriculteurs.html", "de 310 000 en 1982 à 250 000 en 2019", 250000),
}
C = Calculs(__file__, LUS)
B = C.brut


def main():
    e = L.eurostat(B / "eurostat/nama_10_a10_e_agriculture_fr.json").pivot_table(index="time", columns="na_item",
                                                                                   values="valeur")
    der = e.index.max()
    C.res("AGRI-01", der, "Emploi dans l'agriculture, la sylviculture et la pêche", e.loc[der, "EMP_DC"], "milliers",
          der, "EUROSTAT-EMPLOI-AGRICOLE", "M1", "500 000 emplois agricoles en plus",
          f"dont {e.loc[der, 'SAL_DC']:.0f} milliers de salariés ; +500 000 = "
          f"+{500 / e.loc[der, 'EMP_DC'] * 100:.0f} %", 0)
    C.res("AGRI-01", f"2000 → {der}", "Emplois perdus dans la branche", e.loc["2000", "EMP_DC"] - e.loc[der, "EMP_DC"],
          "milliers", der, "EUROSTAT-EMPLOI-AGRICOLE", "M1", "", f"{e.loc['2000', 'EMP_DC']:.0f} milliers en 2000", 0)
    C.verifier()
    C.res("AGRI-02", "2019", "Agriculteurs exploitants en emploi", C.v("exploitants_2019"), "personnes", "2019",
          "INSEE-FOCUS-AGRICULTEURS", "M2", "400 000 paysans", f"plus {C.v('ouvriers_2019'):.0f} ouvriers agricoles", 0)
    C.res("AGRI-02", "1982", "Agriculteurs exploitants en emploi", C.v("exploitants_1982"), "personnes", "1982",
          "INSEE-FOCUS-AGRICULTEURS", "M2", "7 millions à la Libération", "le chiffre de 1945-1946 n'est pas dans la source", 0)
    C.ecrire()


if __name__ == "__main__":
    main()
