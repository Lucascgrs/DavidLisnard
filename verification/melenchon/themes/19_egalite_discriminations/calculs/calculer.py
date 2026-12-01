"""Mélenchon, thème 19 — Égalité femmes-hommes et discriminations : calculs à partir de brut/.

python -m verification melenchon calculer 19   → calculs/resultats.csv
"""
from verification.commun.calculs import Calculs

INSEE = "insee/focus_ecarts_salaire_2024.html"
LUS = {
    "ecart_revenu": (INSEE, "le revenu salarial moyen des femmes est inférieur de 21,8 % à celui des hommes", 21.8),
    "ecart_eqtp": (INSEE, "les femmes gagnent en moyenne 21,8 % de moins en revenu salarial et 14,0 % de moins en "
                   "équivalent temps plein", 14.0),
    "rang_2017": ("ilga/rainbow_europe_map_2017.pdf", "Norway United Kingdom Belgium France Portugal Finland, Denmark", 5),
    "rang_2026": ("ilga/rainbow_map_2026.html", "France retains 15th place in the ranking", 15),
}
C = Calculs(__file__, LUS)


def main():
    C.verifier()
    C.res("EGAL-01", "secteur privé, 2024", "Écart de revenu salarial moyen (femmes par rapport aux hommes)",
          C.v("ecart_revenu"), "%", "2024", "INSEE-FOCUS-ECARTS-SALAIRE-2024", "M1", "22 %",
          f"à temps de travail égal (équivalent temps plein) : {C.v('ecart_eqtp')} %", 1)
    C.res("EGAL-02", "mai 2017", "Rang de la France (droits LGBTI, lois et politiques)", C.v("rang_2017"), "rang",
          "2017", "ILGA-RAINBOW-MAP-2017", "M2", "cinquième", "après Malte, la Norvège, le Royaume-Uni et la Belgique",
          0)
    C.res("EGAL-02", "mai 2026", "Rang de la France (droits LGBTI, lois et politiques)", C.v("rang_2026"), "rang",
          "2026", "ILGA-RAINBOW-MAP-2026", "M2", "quinzième", "sur 49 pays, score de 60 %", 0)
    temps_partiel_et_naissances()
    C.ecrire()


def temps_partiel_et_naissances():
    from verification.commun import lecture as L
    t = L.eurostat(C.brut / "eurostat/lfsa_epgaed_fr_temps_partiel.json")
    t = t[t.worktime == "PT"].pivot_table(index="time", columns="sex", values="valeur")
    for an in ["2015", "2024", "2025"]:
        C.res("EGAL-03", an, "Part des femmes parmi les personnes à temps partiel (15-64 ans)", t.loc[an, "F"] / t.loc[an, "T"] * 100,
              "%", an, "EUROSTAT-TEMPS-PARTIEL", "M3", "80 %",
              f"{t.loc[an, 'F']:.0f} milliers de femmes sur {t.loc[an, 'T']:.0f} milliers (salariés et non-salariés)", 1)
    n = L.eurostat(C.brut / "eurostat/demo_find_fr_hors_mariage.json").set_index("time").valeur
    for an in [n.index.min(), "2022", "2023", n.index.max()]:
        C.res("EGAL-04", an, "Part des naissances hors mariage", n[an], "%", an, "EUROSTAT-NAISSANCES-HORS-MARIAGE", "M4",
              "un sur dix (1958) → 60 % aujourd'hui", "" if an not in ("2022", "2023") else "baisse brutale entre 2022 et 2023, probablement une rupture de série (non documentée ici)", 1)
    graphique_naissances(n)


def graphique_naissances(n):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#b9b8b3", "xtick.color": "#52514e", "ytick.color": "#52514e"})
    g = C.ici / "graphiques"
    g.mkdir(exist_ok=True)
    x = [int(a) for a in n.index]
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=200)
    ax.plot(x, n.values, color="#2a78d6", lw=2.2, marker="o", ms=3)
    for a in [n.index.min(), "2022", n.index.max()]:
        ax.annotate(f"{n[a]:.1f} %".replace(".", ","), (int(a), n[a]), textcoords="offset points", xytext=(0, 8), ha="center",
                    fontsize=8.5)
    ax.axhline(60, color="#eb6834", lw=1.4, ls="--")
    ax.text(x[0], 61.2, "Il dit « 60 % » aujourd'hui", fontsize=8.5, color="#0b0b0b")
    ax.axhline(10, color="#eb6834", lw=1.4, ls=":")
    ax.text(x[0], 11.2, "Il dit « un sur dix » en 1958 (année absente de la série)", fontsize=8.5, color="#0b0b0b")
    ax.set_ylim(0, 75)
    ax.set_ylabel("% des naissances")
    ax.grid(axis="y", color="#e4e3df", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title("Naissances hors mariage en France", loc="left", fontsize=12, color="#0b0b0b")
    fig.text(0.01, 0.01, "Baisse brutale entre 2022 et 2023 : probablement une rupture de série. Source : Eurostat (demo_find), données de l'Insee.", fontsize=7.5,
             color="#52514e")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(g / "naissances_hors_mariage.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
