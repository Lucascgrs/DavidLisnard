"""Repères : téléchargement des sources brutes.  python -m verification reperes telecharger [--forcer]"""
import sys

from verification.commun.sources import Source, inscrire, telecharger
from verification.reperes import BRUT, CATALOGUE

EUROSTAT = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
CCBY = "CC BY 4.0"
UE = ["EU27_2020", "FR", "DE", "IT", "ES", "NL", "BE", "AT", "SE", "DK", "FI", "PL", "PT", "IE", "EL", "CZ", "HU",
      "RO", "SK", "SI", "HR", "BG", "LT", "LV", "EE", "LU", "CY", "MT"]


def es(id_source, titre, code, fichier, reperes, **params):
    return Source(id_source, "Eurostat", titre, "A", EUROSTAT + code, f"eurostat/{fichier}", reperes, licence=CCBY,
                  params={"geo": UE, **params})


SOURCES = [
    es("EUROSTAT-REVENU-RELATIF-65", "Revenu médian relatif des 65 ans et plus (ilc_pnp2)", "ilc_pnp2",
       "ilc_pnp2.json", ["REP-RET-01"], sex="T", sinceTimePeriod="2015"),
    es("EUROSTAT-PAUVRETE-AGE", "Taux de risque de pauvreté (60 % du revenu médian) par âge (ilc_li02)", "ilc_li02",
       "ilc_li02.json", ["REP-RET-02", "REP-SOC-02"], statinfo="MED_EI", rskpovth="B_60", sex="T", unit="PC",
       age=["TOTAL", "Y_LT18", "Y18-64", "Y_GE65"], sinceTimePeriod="2015"),
    es("EUROSTAT-PAUVRETE-AVANT-TRANSFERTS", "Taux de risque de pauvreté avant transferts sociaux, pensions comprises "
       "dans les revenus (ilc_li10)", "ilc_li10", "ilc_li10.json", ["REP-SOC-02"], statinfo="MED_EI", rskpovth="B_60", sex="T",
       unit="PC", age="TOTAL", sinceTimePeriod="2015"),
    es("EUROSTAT-EMPLOI", "Taux d'emploi par âge (lfsi_emp_a)", "lfsi_emp_a", "lfsi_emp_a.json", ["REP-TRA-01"],
       indic_em="EMP_LFS", sex="T", unit="PC_POP", age=["Y15-64", "Y20-64", "Y55-64", "Y15-24"], sinceTimePeriod="2005"),
    es("EUROSTAT-COFOG-FONCTIONS", "Dépenses publiques par fonction : protection sociale, santé, enseignement, "
       "culture, défense (gov_10a_exp)", "gov_10a_exp", "gov_10a_exp_fonctions.json",
       ["REP-SOC-01", "REP-ECOLE-01", "REP-CULT-01"], sector="S13", na_item="TE", unit="PC_GDP",
       cofog99=["TOTAL", "GF10", "GF07", "GF09", "GF0802", "GF08", "GF02"], sinceTimePeriod="2015"),
    es("EUROSTAT-SANTE-FINANCEMENT", "Dépenses courantes de santé par mode de financement (hlth_sha11_hf)",
       "hlth_sha11_hf", "hlth_sha11_hf.json", ["REP-SANTE-01", "REP-SANTE-02"], icha11_hf=["TOT_HF", "HF3"],
       unit=["PC_CHE", "PC_GDP"], sinceTimePeriod="2015"),
    es("EUROSTAT-MEDECINS", "Médecins en exercice pour 100 000 habitants (hlth_rs_prs2)", "hlth_rs_prs2",
       "hlth_rs_prs2.json", ["REP-SANTE-03"], unit="P_HTHAB", wstatus="PRACT", med_spec="PHYS", sinceTimePeriod="2012"),
    es("EUROSTAT-ELEVES-ENSEIGNANT", "Nombre d'élèves par enseignant (educ_uoe_perp04)", "educ_uoe_perp04",
       "educ_uoe_perp04.json", ["REP-ECOLE-02"], isced11=["ED1", "ED2", "ED3"], sinceTimePeriod="2015"),
    es("EUROSTAT-PRIX-ELEC-MENAGES", "Prix de l'électricité des ménages, consommation de 2 500 à 4 999 kWh, toutes "
       "taxes comprises (nrg_pc_204)", "nrg_pc_204", "nrg_pc_204.json", ["REP-NRJ-01"], nrg_cons="KWH2500-4999",
       unit="KWH", tax="I_TAX", currency="EUR", sinceTimePeriod="2019-S1"),
]


def main(forcer: bool = False) -> None:
    echecs = []
    for s in SOURCES:
        try:
            telecharger(s, BRUT, forcer=forcer)
            inscrire(s, BRUT, CATALOGUE)
            print(f"  ok  {s.id_source:34} {s.fichier}")
        except Exception as e:  # noqa: BLE001
            echecs.append(s.id_source)
            print(f"  ÉCHEC {s.id_source}: {e}")
    print(f"{len(SOURCES) - len(echecs)}/{len(SOURCES)} sources présentes" + (f" ; échecs : {echecs}" if echecs else ""))


if __name__ == "__main__":
    main(forcer="--forcer" in sys.argv)
