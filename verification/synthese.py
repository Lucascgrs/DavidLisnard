"""python -m verification synthese : registre_affirmations.csv (tous thèmes) et SYNTHESE.md (tous les verdicts)."""
import csv
from collections import Counter
from pathlib import Path

from .commun.personnes import personne
from .controles import ECHELLE, lire_csv, verdicts


COULEURS = {"exact": "#1a8a5a", "plutôt exact": "#7cc9a1", "trompeur": "#f0a35e", "faux": "#d1495b",
            "invérifiable": "#b9b8b3", "opinion ou promesse": "#e4e2dc"}


def graphique_verdicts(qui, par_theme) -> Path:
    """synthese_verdicts.png à côté de SYNTHESE.md : une barre par thème, découpée par verdict."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.edgecolor": "#b9b8b3", "xtick.color": "#52514e",
                         "ytick.color": "#0b0b0b"})
    noms = [rows[0]["theme"] for _, rows in par_theme][::-1]
    comptes = [Counter(r["verdict"] for r in rows) for _, rows in par_theme][::-1]
    fig, ax = plt.subplots(figsize=(9, 0.42 * len(noms) + 1.6), dpi=200)
    gauche = [0] * len(noms)
    for e in ECHELLE:
        v = [c.get(e, 0) for c in comptes]
        ax.barh(noms, v, left=gauche, color=COULEURS[e], label=e.capitalize(), height=0.66, edgecolor="white", linewidth=1.5)
        for i, (g, x) in enumerate(zip(gauche, v)):
            if x:
                ax.text(g + x / 2, i, str(x), ha="center", va="center", fontsize=8,
                        color="white" if e in ("exact", "faux") else "#0b0b0b")
        gauche = [g + x for g, x in zip(gauche, v)]
    total = Counter(r["verdict"] for _, rows in par_theme for r in rows)
    n = sum(total.values())
    justes = total.get("exact", 0) + total.get("plutôt exact", 0)
    fig.text(0.01, 0.985, f"{qui.nom} : {n} affirmations vérifiées, {justes} exactes ou plutôt exactes ({justes / n * 100:.0f} %)",
             fontsize=11.5, color="#0b0b0b", va="top")
    fig.text(0.01, 0.955, "Nombre d'affirmations par verdict et par thème", fontsize=9, color="#52514e", va="top")
    ax.legend(frameon=False, ncol=6, loc="upper left", bbox_to_anchor=(0, -0.04), fontsize=8, handlelength=1.2,
              columnspacing=1.0)
    ax.set_xlabel("")
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#e4e3df", lw=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    sortie = qui.synthese.parent / "synthese_verdicts.png"
    fig.savefig(sortie)
    plt.close(fig)
    return sortie


def ecrire_synthese(cle: str | None = None) -> str:
    qui = personne(cle)
    REGISTRE, SYNTHESE = qui.registre, qui.synthese
    lignes, par_theme = [], []
    for d in sorted(p for p in qui.themes.iterdir() if p.is_dir()):
        aff = d / "affirmations.csv"
        if not aff.exists():
            continue
        v = verdicts(d / "analyse.md") if (d / "analyse.md").exists() else {}
        rows = lire_csv(aff)
        for r in rows:
            r["verdict"] = v.get(r["id"], "en attente")
            r["dossier"] = d.name
        lignes += rows
        par_theme.append((d, rows))
    if not lignes:
        return "Aucun thème avec affirmations.csv"
    champs = list(lignes[0].keys())
    with open(REGISTRE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs)
        w.writeheader()
        w.writerows(lignes)
    total = Counter(r["verdict"] for r in lignes)
    md = [f"# Synthèse de la vérification des affirmations de {qui.nom}", "",
          f"{len(lignes)} affirmations et mesures dans {len(par_theme)} thème(s) terminé(s) ou en cours. Fichier "
          "complet : `registre_affirmations.csv`. Détail et preuves : `themes/<thème>/analyse.md`.", "",
          "| Verdict | Nombre |", "| --- | --- |"]
    md += [f"| {e.capitalize()} | {total.get(e, 0)} |" for e in ECHELLE]
    if total.get("en attente"):
        md.append(f"| En attente | {total['en attente']} |")
    graphique = graphique_verdicts(qui, par_theme)
    md += ["", f"![Verdicts par thème]({graphique.name})"]
    for d, rows in par_theme:
        md += ["", f"## {rows[0]['theme']}", "", f"Analyse : `themes/{d.name}/analyse.md`", "",
               "| Id | Date | Citation | Verdict |", "| --- | --- | --- | --- |"]
        for r in rows:
            cit = r["citation"].replace("|", "/")
            cit = cit if len(cit) <= 140 else cit[:137] + "…"
            md.append(f"| {r['id']} | {r['date']} | « {cit} » | {r['verdict'].capitalize()} |")
    SYNTHESE.write_text("\n".join(md) + "\n", encoding="utf-8")
    return f"{len(lignes)} affirmations → {REGISTRE.name}, {SYNTHESE.name}"
