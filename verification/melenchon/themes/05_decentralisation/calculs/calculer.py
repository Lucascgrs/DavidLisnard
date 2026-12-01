"""Mélenchon, thème 5 — Décentralisation et collectivités : calculs à partir de brut/.

python -m verification melenchon calculer 5   → calculs/resultats.csv
"""
import pandas as pd

from verification.commun.calculs import Calculs

C = Calculs(__file__)
B = C.brut
DATE_DEBAT = pd.Timestamp("2026-08-27")


def main():
    d = pd.read_csv(B / "interieur/rne_maires_2026-11-20.csv", sep=";", dtype=str)
    naissance = pd.to_datetime(d["Date de naissance"], errors="coerce")
    age = (DATE_DEBAT - naissance).dt.days / 365.25
    csp = d["Libellé de la catégorie socio-professionnelle"].fillna("")
    retraite = csp.str.startswith(("Ancien", "Ancienne", "Retraité"))
    n = len(d)
    C.res("DEC-01", "maires en fonction", "Part des maires de 60 ans ou plus", (age >= 60).mean() * 100, "%", "2026",
          "RNE-MAIRES", "M1", "80 % ont la soixantaine et plus", f"{n} maires ; âge au jour du débat (27/08/2026)", 1)
    C.res("DEC-01", "maires en fonction", "Part des maires retraités (catégorie « ancien … »)", retraite.mean() * 100, "%",
          "2026", "RNE-MAIRES", "M1", "80 % sont partis en retraite", "", 1)
    C.res("DEC-01", "maires en fonction", "Part des maires de 60 ans ou plus et retraités",
          ((age >= 60) & retraite).mean() * 100, "%", "2026", "RNE-MAIRES", "M1", "80 %", "", 1)
    collectivites()
    C.ecrire()


def collectivites():
    """DEC-02 : « près de 60 % de l'investissement public », « environ 7,6 % de la dette publique » (vœu LFI)."""
    from verification.commun import lecture as L
    e = L.eurostat(B / "eurostat/gov_10a_main_investissement_secteurs.json")
    p = e[e.unit == "MIO_EUR"].pivot_table(index=["geo", "time"], columns="sector", values="valeur")
    fr = p.loc["FR"]
    part = fr["S1313"] / fr["S13"] * 100
    src = "EUROSTAT-INVESTISSEMENT-SECTEURS"
    for an in ["2023", "2024", "2025"]:
        C.res("DEC-02", f"France, {an}", "Investissement des administrations locales / investissement public total", part[an], "%", an,
              src, "M2", "près de 60 %", f"{fr.loc[an, 'S1313'] / 1e3:.1f} Md€ sur {fr.loc[an, 'S13'] / 1e3:.1f} Md€", 1)
    d = L.eurostat(B / "eurostat/gov_10a_exp_investissement_defense_fr.json").pivot_table(index="time", columns="cofog99",
                                                                                            values="valeur")
    an = d["GF02"].dropna().index.max()
    civil = fr.loc[an, "S1313"] / (fr.loc[an, "S13"] - d.loc[an, "GF02"]) * 100
    C.res("DEC-02", f"France, {an}, hors défense", "Investissement local / investissement public civil", civil, "%", an,
          src + " ; EUROSTAT-INVESTISSEMENT-DEFENSE", "M2", "près de 60 %", "", 1)
    ue = p.loc["EU27_2020"].loc["2024"]
    C.res("DEC-02", "UE à 27, 2024", "Investissement local / investissement public total", ue["S1313"] / ue["S13"] * 100, "%", "2024",
          src, "M2", "", "", 1)
    q = L.eurostat(B / "eurostat/gov_10q_ggdebt_fr_secteurs.json")
    q = q[q.unit == "MIO_EUR"].pivot_table(index="time", columns="sector", values="valeur")
    t = q.index.max()
    C.res("DEC-02", f"France, {t}", "Dette des administrations locales / dette publique", q.loc[t, "S1313"] / q.loc[t, "S13"] * 100,
          "%", t[:4], "EUROSTAT-DETTE-LOCALE-TRIM", "M2", "environ 7,6 %",
          f"{q.loc[t, 'S1313'] / 1e3:.1f} Md€ sur {q.loc[t, 'S13'] / 1e3:.1f} Md€", 1)
    graphique(part[["2025"]].iloc[0], civil, ue["S1313"] / ue["S13"] * 100)


def graphique(part2025, civil, ue):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#b9b8b3", "xtick.color": "#52514e", "ytick.color": "#0b0b0b"})
    g = C.ici / "graphiques"
    g.mkdir(exist_ok=True)
    lignes = [("David Lisnard dit (23/11/2026)", 70, "#eb6834"), ("LFI dit (vœu, 06/11/2026)", 60, "#eda100"),
              ("Données, France 2025", part2025, "#2a78d6"), ("Données, France 2024, hors défense", civil, "#9ec0ea"),
              ("Données, moyenne de l'UE 2024", ue, "#b9b8b3")][::-1]
    fig, ax = plt.subplots(figsize=(7.5, 3.9), dpi=200)
    ax.barh([l[0] for l in lignes], [l[1] for l in lignes], color=[l[2] for l in lignes], height=0.62)
    for i, l in enumerate(lignes):
        ax.text(l[1] + 0.8, i, f"{l[1]:.0f} %" if l[1] in (70, 60) else f"{l[1]:.1f} %".replace(".", ","), va="center",
                fontsize=9)
    ax.set_xlim(0, 80)
    ax.set_xlabel("part des collectivités dans l'investissement public, %")
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#e4e3df", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title("Les collectivités font quelle part de l'investissement public ?", loc="left", fontsize=11.5, color="#0b0b0b")
    fig.text(0.01, 0.01, "Formation brute de capital fixe des administrations locales / ensemble des administrations. "
             "Source : Eurostat (gov_10a_main, gov_10a_exp).", fontsize=7.5, color="#52514e")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(g / "investissement_collectivites_lisnard_lfi.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
