"""Repères : calculs à partir de brut/ (fichiers Eurostat téléchargés par telecharger.py).

python -m verification reperes calculer   → calculs/resultats.csv, calculs/graphiques/

Chaque chiffre est lu tel quel dans la série d'Eurostat (aucune estimation). La « dernière année » d'un classement est
la plus récente où au moins 20 pays de l'UE ont une valeur ; le rang ne compte que les 27 pays (pas la moyenne UE).
"""
import csv

import pandas as pd

from verification.commun import lecture as L
from verification.reperes import BRUT, CALCULS, GRAPHIQUES

SORTIE = CALCULS / "resultats.csv"
UE = "EU27_2020"
NOMS = {"EU27_2020": "UE à 27", "FR": "France", "DE": "Allemagne", "IT": "Italie", "ES": "Espagne", "NL": "Pays-Bas",
        "BE": "Belgique", "AT": "Autriche", "SE": "Suède", "DK": "Danemark", "FI": "Finlande", "PL": "Pologne",
        "PT": "Portugal", "IE": "Irlande", "EL": "Grèce", "CZ": "Tchéquie", "HU": "Hongrie", "RO": "Roumanie",
        "SK": "Slovaquie", "SI": "Slovénie", "HR": "Croatie", "BG": "Bulgarie", "LT": "Lituanie", "LV": "Lettonie",
        "EE": "Estonie", "LU": "Luxembourg", "CY": "Chypre", "MT": "Malte"}
R: list[dict] = []


def res(rep, variante, grandeur, valeur, unite, annee, sources, section, note=""):
    R.append({"repere": rep, "variante": variante, "grandeur": grandeur, "valeur": round(float(valeur), 4),
              "unite": unite, "annee": annee, "sources": sources, "methode": section, "note": note})


def serie(fichier: str, **filtre) -> pd.DataFrame:
    """Tableau pays × période d'un fichier Eurostat, après filtre sur les autres dimensions."""
    d = L.eurostat(BRUT / "eurostat" / f"{fichier}.json")
    for k, v in filtre.items():
        d = d[d[k] == v]
    return d.pivot_table(index="geo", columns="time", values="valeur")


def derniere(p: pd.DataFrame) -> str:
    return [c for c in p.columns if p[c].drop(UE, errors="ignore").notna().sum() >= 20][-1]


def rang(p: pd.DataFrame, annee: str, decroissant: bool = True) -> tuple[int, int]:
    s = p[annee].drop(UE, errors="ignore").dropna()
    return int(s.rank(ascending=not decroissant, method="min")["FR"]), len(s)


def comparer(rep, p, annee, grandeur, unite, source, section, pays=("FR", UE, "DE"), decroissant=True, suffixe=""):
    for g in pays:
        if g in p.index and pd.notna(p.loc[g, annee]):
            res(rep, NOMS[g] + suffixe, grandeur, p.loc[g, annee], unite, annee, source, section)
    r, n = rang(p, annee, decroissant)
    res(rep, "rang de la France" + suffixe + ("" if decroissant else " (du plus bas au plus haut)"), grandeur, r,
        f"sur {n}", annee, source, section)


# ── M1 Retraités : revenu relatif et pauvreté par âge ────────────────────────────────────────────────────────────
def retraites():
    p = serie("ilc_pnp2")
    a = derniere(p)
    comparer("REP-RET-01", p, a, "Revenu médian des 65 ans et plus rapporté à celui des moins de 65 ans", "ratio",
             "EUROSTAT-REVENU-RELATIF-65", "M1")
    pauv = {age: serie("ilc_li02", age=age) for age in ["TOTAL", "Y_GE65", "Y18-64", "Y_LT18"]}
    a = derniere(pauv["Y_GE65"])
    for age, nom in [("Y_GE65", "65 ans et plus"), ("TOTAL", "ensemble"), ("Y18-64", "18-64 ans"), ("Y_LT18", "moins de 18 ans")]:
        for g in ("FR", UE, "DE"):
            res("REP-RET-02", f"{NOMS[g]}, {nom}", "Taux de risque de pauvreté (60 % du revenu médian)",
                pauv[age].loc[g, a], "%", a, "EUROSTAT-PAUVRETE-AGE", "M1")
    r, n = rang(pauv["Y_GE65"], a, decroissant=False)
    res("REP-RET-02", "rang de la France, 65 ans et plus (du plus bas au plus haut)", "Taux de risque de pauvreté", r,
        f"sur {n}", a, "EUROSTAT-PAUVRETE-AGE", "M1")
    return pauv, a


# ── M2 Emploi ────────────────────────────────────────────────────────────────────────────────────────────────────
def emploi():
    s = {age: serie("lfsi_emp_a", age=age) for age in ["Y55-64", "Y15-64"]}
    a = derniere(s["Y55-64"])
    comparer("REP-TRA-01", s["Y55-64"], a, "Taux d'emploi des 55-64 ans", "%", "EUROSTAT-EMPLOI", "M2")
    for g in ("FR", UE, "DE"):
        res("REP-TRA-01", f"{NOMS[g]}, 15-64 ans", "Taux d'emploi des 15-64 ans", s["Y15-64"].loc[g, a], "%", a,
            "EUROSTAT-EMPLOI", "M2")
    return s["Y55-64"]


# ── M3 Dépenses publiques par fonction ──────────────────────────────────────────────────────────────────────────
def fonctions():
    sorties = {}
    for code, rep, nom in [("GF10", "REP-SOC-01", "Dépense publique de protection sociale"),
                           ("GF09", "REP-ECOLE-01", "Dépense publique d'enseignement"),
                           ("GF0802", "REP-CULT-01", "Dépense publique pour les services culturels")]:
        p = serie("gov_10a_exp_fonctions", cofog99=code)
        a = derniere(p)
        comparer(rep, p, a, nom, "% du PIB", "EUROSTAT-COFOG-FONCTIONS", "M3")
        sorties[code] = (p, a)
    return sorties


# ── M4 Pauvreté avant et après transferts sociaux ───────────────────────────────────────────────────────────────
def transferts():
    avant, apres = serie("ilc_li10"), serie("ilc_li02", age="TOTAL")
    a = derniere(avant)
    for g in ("FR", UE):
        res("REP-SOC-02", f"{NOMS[g]}, avant transferts (pensions comptées comme revenus)", "Taux de risque de pauvreté",
            avant.loc[g, a], "%", a, "EUROSTAT-PAUVRETE-AVANT-TRANSFERTS", "M4")
        res("REP-SOC-02", f"{NOMS[g]}, après transferts", "Taux de risque de pauvreté", apres.loc[g, a], "%", a,
            "EUROSTAT-PAUVRETE-AGE", "M4")
        res("REP-SOC-02", f"{NOMS[g]}, baisse due aux transferts", "Taux de risque de pauvreté",
            avant.loc[g, a] - apres.loc[g, a], "points", a, "EUROSTAT-PAUVRETE-AVANT-TRANSFERTS EUROSTAT-PAUVRETE-AGE", "M4")


# ── M5 Santé ────────────────────────────────────────────────────────────────────────────────────────────────────
def sante():
    rac = serie("hlth_sha11_hf", icha11_hf="HF3", unit="PC_CHE")
    a = derniere(rac)
    comparer("REP-SANTE-01", rac, a, "Paiements directs des ménages (reste à charge) en part des dépenses de santé",
             "%", "EUROSTAT-SANTE-FINANCEMENT", "M5", decroissant=False)
    tot = serie("hlth_sha11_hf", icha11_hf="TOT_HF", unit="PC_GDP")
    a2 = derniere(tot)
    comparer("REP-SANTE-02", tot, a2, "Dépenses courantes de santé", "% du PIB", "EUROSTAT-SANTE-FINANCEMENT", "M5")
    med = serie("hlth_rs_prs2")
    a3 = derniere(med)
    comparer("REP-SANTE-03", med, a3, "Médecins en exercice", "pour 100 000 habitants", "EUROSTAT-MEDECINS", "M5",
             pays=("FR", "DE", "IT", "ES"))
    return rac, a


# ── M6 Élèves par enseignant ────────────────────────────────────────────────────────────────────────────────────
def ecole():
    for niveau, nom in [("ED1", "primaire"), ("ED2", "collège"), ("ED3", "lycée")]:
        p = serie("educ_uoe_perp04", isced11=niveau)
        a = derniere(p)
        comparer("REP-ECOLE-02", p, a, f"Élèves par enseignant, {nom}", "élèves", "EUROSTAT-ELEVES-ENSEIGNANT", "M6",
                 suffixe=f", {nom}")


# ── M7 Prix de l'électricité des ménages ────────────────────────────────────────────────────────────────────────
def electricite():
    p = serie("nrg_pc_204")
    a = derniere(p)
    comparer("REP-NRJ-01", p, a, "Prix de l'électricité des ménages (2 500 à 4 999 kWh par an), toutes taxes", "€/kWh",
             "EUROSTAT-PRIX-ELEC-MENAGES", "M7")
    return p, a


# ── Graphiques ──────────────────────────────────────────────────────────────────────────────────────────────────
def _fig(titre, source):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    GRAPHIQUES.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    ax.set_title(titre, loc="left", fontsize=12)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    fig.text(0.01, 0.01, source, fontsize=8, color="#555")
    return plt, fig, ax


def _fin(plt, fig, nom):
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(GRAPHIQUES / nom)
    plt.close(fig)


def classement(p, annee, titre, unite, source, nom, fmt="{:.1f}"):
    """Barres horizontales des 27 pays et de la moyenne UE, France en bleu, UE en gris foncé."""
    s = p[annee].dropna().sort_values()
    plt, fig, ax = _fig(titre, source)
    fig.set_size_inches(9, 7.2)
    couleurs = ["#1d4fb8" if g == "FR" else "#4c5670" if g == UE else "#c4ccdb" for g in s.index]
    ax.barh([NOMS.get(g, g) for g in s.index], s.values, color=couleurs)
    for i, (g, v) in enumerate(s.items()):
        ax.text(v, i, " " + fmt.format(v).replace(".", ","), va="center", fontsize=7.5,
                fontweight="bold" if g in ("FR", UE) else "normal")
    ax.tick_params(axis="y", labelsize=8)
    ax.set_xlabel(unite)
    ax.grid(axis="x", color="#e5e5e5")
    _fin(plt, fig, nom)


def graphiques(pauv, a_pauv, emp55, rac, a_rac, fonc, elec, a_elec):
    # Pauvreté par âge, France et UE
    plt, fig, ax = _fig(f"Taux de pauvreté par âge en {a_pauv} : les retraités sont les moins exposés",
                        "Source : Eurostat, enquête SRCV (ilc_li02), seuil de 60 % du revenu médian.")
    ages = [("Y_LT18", "Moins de 18 ans"), ("Y18-64", "18-64 ans"), ("Y_GE65", "65 ans et plus"), ("TOTAL", "Ensemble")]
    x = range(len(ages))
    for dx, g, c in [(-0.2, "FR", "#1d4fb8"), (0.2, UE, "#a3a8b3")]:
        v = [pauv[a].loc[g, a_pauv] for a, _ in ages]
        ax.bar([i + dx for i in x], v, width=0.38, color=c, label=NOMS[g])
        for i, y in zip(x, v):
            ax.text(i + dx, y + 0.3, f"{y:.1f}".replace(".", ","), ha="center", fontsize=8.5)
    ax.set_xticks(list(x), [n for _, n in ages])
    ax.set_ylabel("% de la tranche d'âge")
    ax.legend(frameon=False)
    ax.grid(axis="y", color="#e5e5e5")
    _fin(plt, fig, "pauvrete_par_age.png")
    # Emploi des seniors
    plt, fig, ax = _fig("Taux d'emploi des 55-64 ans", "Source : Eurostat, enquête sur les forces de travail (lfsi_emp_a).")
    for g, c in [("DE", "#eb6834"), (UE, "#8a8984"), ("FR", "#1d4fb8")]:
        s = emp55.loc[g].dropna()
        ax.plot(s.index.astype(int), s.values, color=c, lw=2.4 if g == "FR" else 1.8, label=NOMS[g])
        ax.annotate(f"{NOMS[g]} {s.iloc[-1]:.1f} %".replace(".", ","), (int(s.index[-1]), s.iloc[-1]),
                    xytext=(6, 0), textcoords="offset points", va="center", fontsize=9)
    ax.set_ylabel("% des 55-64 ans en emploi")
    fin = int(emp55.columns[-1])
    ax.set_xlim(2004, fin + 5)
    ax.set_xticks(range(2005, fin + 1, 5))
    ax.grid(axis="y", color="#e5e5e5")
    _fin(plt, fig, "emploi_seniors.png")
    classement(rac, a_rac, f"Reste à charge des ménages en part des dépenses de santé, {a_rac}", "% des dépenses de santé",
               "Source : Eurostat, comptes de la santé (hlth_sha11_hf, HF3 : paiements directs des ménages).",
               "reste_a_charge_sante.png")
    p, a = fonc["GF10"]
    classement(p, a, f"Dépense publique de protection sociale, {a}", "% du PIB",
               "Source : Eurostat, dépenses des administrations par fonction (gov_10a_exp, GF10).", "protection_sociale_ue.png")
    classement(elec, a_elec, f"Prix de l'électricité des ménages, {a_elec.replace('-S', ', semestre ')}", "€/kWh, toutes taxes",
               "Source : Eurostat (nrg_pc_204), consommation de 2 500 à 4 999 kWh par an.", "prix_electricite_menages.png",
               fmt="{:.3f}")


def main():
    CALCULS.mkdir(parents=True, exist_ok=True)
    pauv, a_pauv = retraites()
    emp55 = emploi()
    fonc = fonctions()
    transferts()
    rac, a_rac = sante()
    ecole()
    elec, a_elec = electricite()
    graphiques(pauv, a_pauv, emp55, rac, a_rac, fonc, elec, a_elec)
    with open(SORTIE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(R[0]))
        w.writeheader()
        w.writerows(R)
    for r in R:
        print(f"{r['repere']:13} {r['annee']:8} {r['variante'][:60]:60} {r['valeur']:>10} {r['unite']}")


if __name__ == "__main__":
    main()
