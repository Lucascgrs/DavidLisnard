"""La liste des repères : à quelle question ou critique des commentaires chacun répond, et ses graphiques.

python -m verification reperes registre   → donnees/verification/reperes/reperes.csv

Les questions viennent de la lecture des commentaires Facebook rangés par thème (site de modération) et des
objections des réponses préparées (donnees/moderation/reponses.xlsx). « theme » : numéro du thème de la
vérification (commun/themes.py) auquel le repère se rattache.
"""
import csv

from verification.reperes import DOSSIER

REPERES = {
    "REP-RET-01": dict(theme="09", titre="Niveau de vie des retraités comparé à celui des actifs",
                       question="« Il s'attaque aux retraités, qui ont déjà du mal à vivre »"),
    "REP-RET-02": dict(theme="09", titre="Pauvreté par âge : retraités, actifs, enfants",
                       question="« Les retraités crèvent de faim » ; « Il veut supprimer les aides des plus pauvres »"),
    "REP-TRA-01": dict(theme="06", titre="Taux d'emploi des seniors et de l'ensemble des 15-64 ans",
                       question="« Travailler plus, c'est pour le MEDEF » ; « Qui va embaucher les seniors ? »"),
    "REP-SOC-01": dict(theme="01", titre="Dépense publique de protection sociale",
                       question="« Il va casser la Sécu et la protection sociale »"),
    "REP-SOC-02": dict(theme="17", titre="Pauvreté avant et après les transferts sociaux",
                       question="« Son projet va creuser les inégalités »"),
    "REP-SANTE-01": dict(theme="07", titre="Reste à charge des ménages pour la santé",
                         question="« On devra payer pour se soigner »"),
    "REP-SANTE-02": dict(theme="07", titre="Dépenses de santé",
                         question="« Il va casser l'hôpital » ; « L'hôpital manque de moyens »"),
    "REP-SANTE-03": dict(theme="07", titre="Nombre de médecins",
                         question="« Et les déserts médicaux ? » ; « Pourquoi ne pas former plus de médecins ? »"),
    "REP-ECOLE-01": dict(theme="08", titre="Dépense publique d'enseignement",
                         question="« Il ne parle pas du manque de moyens de l'école »"),
    "REP-ECOLE-02": dict(theme="08", titre="Élèves par enseignant", question="« Il ne parle pas du manque de profs »"),
    "REP-CULT-01": dict(theme="15", titre="Dépense publique pour la culture", question="« Il va couper dans la culture »"),
    "REP-NRJ-01": dict(theme="11", titre="Prix de l'électricité des ménages",
                       question="« Le prix de l'électricité va encore exploser »"),
}

# Graphiques de calculs/graphiques/ : repère → (fichier, légende), comme FIGURES dans conclusions.py.
FIGURES = {
    "REP-RET-02": ("pauvrete_par_age.png", "Taux de pauvreté par âge : France et Union européenne."),
    "REP-TRA-01": ("emploi_seniors.png", "Taux d'emploi des 55-64 ans : France, Allemagne et Union européenne."),
    "REP-SANTE-01": ("reste_a_charge_sante.png", "Reste à charge des ménages pour la santé, pays de l'UE."),
    "REP-SOC-01": ("protection_sociale_ue.png", "Dépense publique de protection sociale, pays de l'UE."),
    "REP-NRJ-01": ("prix_electricite_menages.png", "Prix de l'électricité des ménages, pays de l'UE."),
}


def main() -> None:
    with open(DOSSIER / "reperes.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "theme", "titre", "question", "graphique"])
        w.writeheader()
        for i, r in REPERES.items():
            w.writerow({"id": i, **r, "graphique": FIGURES.get(i, ("",))[0]})
    print(f"{len(REPERES)} repères : {DOSSIER / 'reperes.csv'}")


if __name__ == "__main__":
    main()
