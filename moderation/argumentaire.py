"""Argumentaire de l'onglet « Réponses » du site de modération (demande du 2026-12-01).

Les modérateurs voulaient voir toutes les réponses préparées rangées par thème, sans passer par un commentaire, avec
à côté quelques chiffres clés sourcés et les graphiques de la vérification, pour répondre ou illustrer une réponse.
Ce module range les thèmes des réponses (T1…T60 de reponses.xlsx) dans une douzaine de grands thèmes et donne à
chacun :

- ses chiffres clés : choisis par Claude parmi les affirmations jugées exactes ou plutôt exactes par la vérification
  (donnees/verification/), et toujours écrits avec le chiffre des données publiques, pas celui de la citation ; ou
  parmi les repères (REP-…, verification/reperes/) : des chiffres publics qui répondent aux questions et critiques
  des commentaires, même quand Lisnard n'en a rien dit (leur question est affichée). « attention » dit la nuance
  qu'un contradicteur pourrait opposer ;
- ses graphiques : ceux de la vérification (verification/conclusions.py, FIGURES), copiés dans
  moderation/site/graphiques/ (généré, hors git) ;
- ce qu'il ne faut pas reprendre : les affirmations jugées fausses ou trompeuses, avec la conclusion de la
  vérification (repris tels quels, sans tri).

Rien n'ajoute de fait : chaque nombre d'un chiffre clé (valeur, texte et comparaison) doit figurer dans la section de son
affirmation dans analyse.md, sinon la génération s'arrête (comme verification/site.py pour conclusions.py). Écrit
js/argumentaire.js, lu par le site, à chaque « python -m moderation site deployer » ou « site apercu ».
"""
import csv
import json
import os
import re
import shutil
from pathlib import Path

from commun.config import DONNEES

ICI = Path(__file__).resolve().parent
SITE = ICI / "site"
JS = SITE / "js" / "argumentaire.js"
GRAPHIQUES = SITE / "graphiques"
VERIF = DONNEES / "verification"
VERIFICATION_URL = "https://verification-politique.vercel.app"
EXACTS = ("exact", "plutôt exact")
A_EVITER = ("faux", "trompeur")
FINE, INSECABLE = chr(0x202F), chr(0xA0)  # espaces fine et insécable


def _c(affirmation: str, valeur: str, texte: str, source: str, attention: str = "", comparaison=None) -> dict:
    """Un chiffre clé. comparaison = (titre, unité, (libellé, valeur, rôle)…) ; rôle « fait » (la donnée mise en
    avant) ou « repere » (point de comparaison)."""
    sortie = {"affirmation": affirmation, "valeur": valeur, "texte": texte, "source": source, "attention": attention}
    if comparaison:
        titre, unite, *lignes = comparaison
        sortie["comparaison"] = {"titre": titre, "unite": unite, "lignes": [list(l) for l in lignes]}
    return sortie


# Grands thèmes, dans l'ordre d'affichage. « themes » : thèmes des réponses (reponses.xlsx) ; un thème ajouté par les
# modérateurs (M-…) va dans « Autres sujets », que le site ajoute seul. « dossiers » : numéros des thèmes de la
# vérification dont viennent les affirmations à ne pas reprendre. « graphiques » : affirmations de FIGURES.
GRANDS_THEMES = [
    dict(id="dette", dossiers="01", nom="Dette, dépenses et impôts",
         themes=["T1", "T2", "T6", "T25"],
         chiffres=[
             _c("DETTE-05", "3 484 Md€", "de dette publique au 3e trimestre 2025, soit 117,3 % du PIB.",
                "Eurostat, 2025"),
             _c("DETTE-06", "+46,1 %", "de dette entre 2017 et 2024 (+1 043 Md€), quand le PIB n'a progressé que de 28,1 %.",
                "Eurostat", comparaison=("Hausse de 2017 à 2024", "%", ("Dette publique", "46,1", "fait"),
                                         ("PIB", "28,1", "repere"))),
             _c("DETTE-01", "57 % du PIB", "de dépense publique en 2024. La France était 1re de l'Union européenne en "
                "2022 (58,4 %) et 2023.", "Eurostat, 2024",
                "Depuis 2024, la Finlande (57,9 %) est légèrement devant : ne pas dire « champion du monde ».",
                ("Dépense publique", "% du PIB", ("France, 2022", "58,4", "fait"), ("France, 2024", "57,0", "fait"),
                 ("Finlande, 2024", "57,9", "repere"))),
             _c("DETTE-24", "5,1 % du PIB", "de déficit public en 2025, contre 3,4 % en 2017.", "Eurostat, 2025",
                comparaison=("Déficit public", "% du PIB", ("2017", "3,4", "repere"), ("2025", "5,1", "fait"))),
             _c("DETTE-03", "5,5 fois", "le budget de la Justice : c'est ce que coûtent les intérêts de la dette de "
                "l'État en 2026 (6,9 fois en comptant toutes les administrations).", "Loi de finances 2026",
                comparaison=("Intérêts de la dette rapportés au budget de la Justice, 2026", "fois",
                             ("Dette de l'État", "5,5", "fait"), ("Toutes les administrations", "6,9", "fait"))),
             _c("DETTE-02", "45,4 % du PIB", "de prélèvements obligatoires en 2022 : le taux le plus élevé de l'OCDE.",
                "Insee, OCDE", "Depuis, le Danemark est repassé devant : dire « en 2022 »."),
             _c("DETTE-15", "55 %", "des foyers ne paient pas l'impôt sur le revenu ; les 10 % les plus aisés en "
                "paient 76 %.", "DGFiP, revenus 2023",
                comparaison=("Impôt sur le revenu (revenus 2023)", "%", ("Foyers non imposés", "55", "fait"),
                             ("Part payée par les 10 % les plus aisés", "76", "fait"))),
         ],
         graphiques=["DETTE-03", "DETTE-24", "DETTE-23"]),
    dict(id="economie", dossiers="06", nom="Économie, travail et industrie",
         themes=["T3", "T5", "T20", "T51", "T57"],
         chiffres=[
             _c("ECO-04", "18,8 %", "de chômage chez les 15-24 ans en France, contre 6,6 % en Allemagne et 14,7 % "
                "dans la zone euro.", "Eurostat, 2024",
                comparaison=("Chômage des 15-24 ans, 2024", "%", ("France", "18,8", "fait"),
                             ("Zone euro", "14,7", "repere"), ("Allemagne", "6,6", "repere"))),
             _c("ECO-06", "−0,4 %", "d'activité en neuf mois : le PIB a reculé de 0,2 % au 1er trimestre 2026, "
                "stagné au 2e et reculé de 0,2 % au 3e.", "Eurostat, 2026"),
             _c("ECO-02", "10,2 % du PIB", "pour l'industrie manufacturière en 2024 : 5e part la plus faible de "
                "l'Union européenne (Italie : 15,0 %).", "Eurostat, 2024",
                "L'Espagne est à 10,8 %, presque comme la France.",
                ("Industrie manufacturière, 2024", "% du PIB", ("France", "10,2", "fait"),
                 ("Espagne", "10,8", "repere"), ("Italie", "15,0", "repere"))),
             _c("DETTE-13", "3,3 % du PIB", "d'impôts de production payés par les seules sociétés en 2022, plus du "
                "double de la zone euro (1,5 %).", "Eurostat, Fipeco",
                comparaison=("Impôts de production des sociétés", "% du PIB", ("France (2022)", "3,3", "fait"),
                             ("Zone euro", "1,5", "repere"))),
             _c("DETTE-25", "9,2 %", "de CSG sur les salaires, plus que sur les retraites (8,3 % au plus) et le "
                "chômage (6,2 %) : on paie plus de CSG en travaillant.", "Service-public.fr, 2026",
                comparaison=("Taux de CSG en 2026", "%", ("Salaires", "9,2", "fait"), ("Retraites, taux normal", "8,3", "repere"),
                             ("Chômage, taux normal", "6,2", "repere"))),
             _c("REP-TRA-01", "61,7 %", "des 55-64 ans ont un emploi en 2025, contre 66,4 % dans l'UE et 75,3 % en "
                "Allemagne : moins d'actifs, c'est moins de cotisations pour les retraites.", "Eurostat, 2025",
                comparaison=("Taux d'emploi des 55-64 ans, 2025", "%", ("France", "61,7", "fait"),
                             ("UE à 27", "66,4", "repere"), ("Allemagne", "75,3", "repere"))),
         ],
         graphiques=["REP-TRA-01", "ECO-06", "ECO-07", "ECO-03"]),
    dict(id="etat", dossiers="04 05", nom="État, bureaucratie et collectivités",
         themes=["T4", "T52", "T53"],
         chiffres=[
             _c("BUR-03", "21,4 %", "des emplois sont publics en France, contre 11,6 % en Allemagne.", "OCDE, 2021",
                "En Allemagne, hôpitaux, crèches et services sociaux sont souvent gérés par des associations : l'écart "
                "ne mesure pas à lui seul la bureaucratie.",
                ("Emploi public dans l'emploi total, 2021", "%", ("France", "21,4", "fait"), ("Allemagne", "11,6", "repere"))),
             _c("DEC-01", "62,5 Md€", "de dotations retirées aux communes et intercommunalités depuis 2014 (cumul à "
                "fin 2025).", "Lois de finances, DGCL"),
             _c("DEC-02", "9,0 % du PIB", "pour la dette de toutes les collectivités locales fin 2024 : l'essentiel "
                "de la dette publique est celle de l'État.", "Eurostat, 2024"),
             _c("INS-01", "40 maires", "démissionnent chaque mois depuis 2020 : 3,2 fois plus que sur le mandat "
                "2008-2014.", "Étude AMF-Cevipof, 2025",
                "L'étude est publiée par l'AMF, que David Lisnard présidait (données du ministère de l'Intérieur)."),
         ],
         graphiques=["DEC-04"]),
    dict(id="retraites", dossiers="09", nom="Retraites",
         themes=["T8", "T9", "T49"],
         chiffres=[
             _c("RET-06", "426,7 Md€", "de retraites versées en 2024 : 25,5 % de toute la dépense publique. La France "
                "est 4e de l'Union européenne pour leur poids dans le PIB.", "Eurostat, 2024"),
             _c("DETTE-25", "6,6 %", "de CSG au taux médian des retraités, contre 9,2 % sur les salaires : David "
                "Lisnard propose d'aligner les actifs sur ce taux.", "Service-public.fr, 2026",
                comparaison=("Taux de CSG en 2026", "%", ("Salaires", "9,2", "repere"), ("Retraites, taux normal", "8,3", "repere"),
                             ("Retraites, taux médian", "6,6", "fait"))),
             _c("REP-RET-01", "97 %", "du revenu médian des moins de 65 ans : c'est celui des 65 ans et plus en 2025 "
                "(UE : 91 %, Allemagne : 83 %). La France est 5e de l'Union.", "Eurostat, 2025",
                comparaison=("Revenu médian des 65 ans et plus, en % de celui des moins de 65 ans, 2025", "%",
                             ("France", "97", "fait"), ("UE à 27", "91", "repere"), ("Allemagne", "83", "repere"))),
             _c("REP-RET-02", "11,6 %", "des 65 ans et plus vivent sous le seuil de pauvreté en 2025, contre 16,3 % "
                "de l'ensemble des Français et 22,8 % des enfants.", "Eurostat, 2025",
                "Les petites pensions existent : ne pas dire que tous les retraités sont aisés.",
                ("Taux de pauvreté par âge, 2025", "%", ("Moins de 18 ans", "22,8", "repere"),
                 ("Ensemble", "16,3", "repere"), ("65 ans et plus", "11,6", "fait"))),
         ],
         graphiques=["REP-RET-02", "RET-06"]),
    dict(id="securite", dossiers="02", nom="Sécurité et justice",
         themes=["T12"],
         chiffres=[
             _c("SECU-04", "11,6 juges", "pour 100 000 habitants en France, deux fois moins que la médiane de l'Union "
                "européenne (23,4).", "Conseil de l'Europe (CEPEJ), 2024",
                comparaison=("Juges professionnels pour 100 000 habitants, 2024", "", ("France", "11,6", "fait"),
                             ("Médiane de l'UE", "23,4", "repere"))),
             _c("SECU-01", "+14,7 %", "d'homicides enregistrés entre 2017 et 2022.", "Ministère de l'Intérieur (SSMSI)",
                "La hausse des violences (+44 %) vient aux trois quarts des violences intrafamiliales, bien plus "
                "signalées qu'avant : ne pas la présenter comme une explosion de la délinquance de rue."),
             _c("SECU-05", "11 à 13 %", "des communes seulement ont une police municipale.", "Ministère de l'Intérieur, 2024"),
             _c("SECU-06", "3,5 Md€", "par an : chiffre d'affaires du narcotrafic en France, en fourchette basse.",
                "Sénat", "Ne pas reprendre « 8 milliards » : ce chiffre n'a pas de source publique."),
         ],
         graphiques=["SECU-01"]),
    dict(id="immigration", dossiers="03", nom="Immigration et identité",
         themes=["T11", "T56"],
         chiffres=[
             _c("IMMI-01", "13,5 %", "seulement des premiers titres de séjour de 2025 sont délivrés pour travailler.",
                "Eurostat (ministère de l'Intérieur), 2025",
                "Le premier motif est les études (31 %), devant la famille (24 %).",
                ("Premiers titres de séjour de 2025, par motif", "%", ("Travail", "13,5", "fait"),
                 ("Famille", "24", "repere"), ("Études", "31", "repere"), ("Humanitaire et divers", "31", "repere"))),
             _c("IMMI-04", "1 387 M€", "pour l'Aide médicale d'État en 2024, pour 465 208 bénéficiaires.",
                "Sénat, 2025", "« Deux fois plus qu'il y a quinze ans » n'est pas vérifié : +70 % en dix ans."),
         ],
         graphiques=["IMMI-01"]),
    dict(id="social", dossiers="07 08", nom="Santé, école et protection sociale",
         themes=["T7", "T50", "T13", "T21", "T22"],
         chiffres=[
             _c("REP-SANTE-01", "10,2 %", "des dépenses de santé restent à la charge directe des ménages en 2024, "
                "contre 15,1 % en moyenne dans l'UE : 3e plus bas de l'Union.", "Eurostat, 2024",
                comparaison=("Reste à charge des ménages, 2024", "% des dépenses de santé", ("France", "10,2", "fait"),
                             ("Allemagne", "11,1", "repere"), ("UE à 27", "15,1", "repere"))),
             _c("REP-SANTE-02", "11,3 % du PIB", "de dépenses de santé en 2024 : 3e de l'Union européenne, dont la "
                "moyenne est de 10,2 %.", "Eurostat, 2024", "Le problème est l'organisation plus que le montant."),
             _c("REP-SANTE-03", "393,9", "médecins en exercice pour 100 000 habitants en 2024, contre 475,4 en "
                "Allemagne : la France est 17e sur 26.", "Eurostat, 2024",
                "Le manque est réel : c'est un argument pour former beaucoup plus de médecins.",
                ("Médecins pour 100 000 habitants, 2024", "", ("France", "393,9", "fait"), ("Espagne", "463,8", "repere"),
                 ("Allemagne", "475,4", "repere"), ("Italie", "575,4", "repere"))),
             _c("REP-SOC-01", "23,7 % du PIB", "de dépenses publiques de protection sociale (hors santé) en 2024 : "
                "2e de l'Union européenne, dont la moyenne est de 19,5 %.", "Eurostat, 2024",
                comparaison=("Protection sociale, 2024", "% du PIB", ("France", "23,7", "fait"),
                             ("Allemagne", "20,4", "repere"), ("UE à 27", "19,5", "repere"))),
             _c("REP-SOC-02", "−10,2 points", "de pauvreté grâce aux transferts sociaux (de 26,5 % à 16,3 % en "
                "2025), contre −8,1 points dans l'UE : la France redistribue déjà beaucoup.", "Eurostat, 2025",
                "Après transferts, la pauvreté (16,3 %) est la même que la moyenne européenne : dépenser plus ne "
                "suffit pas."),
             _c("REP-ECOLE-01", "5,1 % du PIB", "de dépense publique d'enseignement en 2024, plus que la moyenne de "
                "l'UE (4,7 %) et que l'Allemagne (4,5 %).", "Eurostat, 2024"),
             _c("REP-ECOLE-02", "17,9 élèves", "par enseignant en primaire en 2024, contre 13,3 dans l'UE (14,7 contre "
                "11,7 au collège) : l'argent n'arrive pas assez dans les classes.", "Eurostat, 2024",
                comparaison=("Élèves par enseignant en primaire, 2024", "", ("France", "17,9", "fait"),
                             ("Allemagne", "15,2", "repere"), ("UE à 27", "13,3", "repere"))),
         ],
         graphiques=["REP-SANTE-01", "REP-SOC-01"]),
    dict(id="logement", dossiers="10", nom="Logement",
         themes=["T54"],
         chiffres=[
             _c("LOG-01", "258 600", "logements commencés en un an, contre plus de 500 000 par an de 1971 à 1975, "
                "avec 10 millions d'habitants de plus.", "Ministère du Logement (SDES)",
                comparaison=("Logements commencés par an", "", ("Douze derniers mois", "258 600", "fait"),
                             ("1971-1975", "500 000", "repere"))),
             _c("LOG-02", "1,0 % du PIB", "de dépenses publiques pour le logement en 2024, le double de la moyenne "
                "européenne (0,5 %), pour une crise du logement sans précédent.", "Eurostat, 2024",
                comparaison=("Dépenses publiques de logement, 2024", "% du PIB", ("France", "1,0", "fait"),
                             ("Union européenne", "0,5", "repere"))),
             _c("LOG-03", "6,0 %", "des recettes fiscales viennent de l'immobilier en France, contre 3,9 % dans "
                "l'OCDE.", "OCDE, 2023",
                comparaison=("Fiscalité immobilière dans les recettes fiscales, 2023", "%", ("France", "6,0", "fait"),
                             ("OCDE", "3,9", "repere"))),
         ],
         graphiques=["LOG-01"]),
    dict(id="energie", dossiers="11 12", nom="Énergie, écologie et agriculture",
         themes=["T23", "T14", "T15"],
         chiffres=[
             _c("REP-NRJ-01", "24,9 centimes", "le kWh d'électricité pour les ménages français au 1er semestre 2026, "
                "contre 28,3 en moyenne dans l'UE et 36,2 en Allemagne.", "Eurostat, 2026",
                comparaison=("Prix de l'électricité des ménages, 1er semestre 2026", "centimes/kWh",
                             ("France", "24,9", "fait"), ("UE à 27", "28,3", "repere"), ("Allemagne", "36,2", "repere"))),
             _c("NRJ-02", "93,9 %", "de l'électricité produite en France en 2024 est décarbonée (nucléaire et "
                "renouvelables).", "Eurostat, 2024"),
             _c("NRJ-03", "0,71 %", "des émissions mondiales de CO2 viennent de la France (1,03 % en comptant ce "
                "qu'elle importe).", "Global Carbon Project",
                comparaison=("Poids de la France dans le monde", "%", ("Émissions de CO2", "0,71", "fait"),
                             ("Émissions, importations comprises", "1,03", "fait"), ("PIB, en pouvoir d'achat", "2,17", "repere"))),
             _c("NRJ-10", "14 réacteurs", "nucléaires devaient être arrêtés d'ici 2035 selon la programmation de "
                "l'énergie d'avril 2020.", "Programmation pluriannuelle de l'énergie, 2020"),
             _c("NRJ-06", "30,85 €/MWh", "de taxe (accise) sur l'électricité des ménages français, contre 20,50 € "
                "pour les ménages allemands.", "DGFiP, loi allemande, 2026",
                "Ne pas comparer avec les 0,50 € de l'industrie allemande : ce ne sont pas les mêmes consommateurs.",
                ("Accise sur l'électricité des ménages", "€/MWh", ("France", "30,85", "fait"), ("Allemagne", "20,50", "repere"))),
             _c("NRJ-11", "37 Md€", "rien que pour raccorder les éoliennes en mer prévues d'ici 2039 (47 Md€ avec "
                "les suivantes).", "RTE, 2025"),
             _c("AGRI-02", "× 2,7", "pour les importations agricoles et alimentaires entre 2000 et 2022 (de 27,9 à "
                "75,0 Md€).", "Eurostat (Douanes)", "En euros courants : une partie de la hausse vient des prix."),
             _c("AGRI-01", "+0,2 Md€", "seulement d'excédent agroalimentaire en 2025, au bord du déficit.",
                "Douanes, Trésor, 2025", "Il ne devient négatif qu'en comptant les produits de la mer."),
         ],
         graphiques=["REP-NRJ-01", "AGRI-01", "NRJ-05"]),
    dict(id="europe", dossiers="13 14", nom="Europe, monde et institutions",
         themes=["T10", "T19", "T16", "T48"],
         chiffres=[
             _c("EUR-01", "98", "en 2022 : le PIB par habitant de la France (en pouvoir d'achat) passe sous la "
                "moyenne de l'Union (100), pour la première fois depuis 1995. Il était à 116 à 118 à la fin des "
                "années 1990.", "Eurostat",
                comparaison=("PIB par habitant en pouvoir d'achat (UE = 100)", "", ("Fin des années 1990", "116", "repere"),
                             ("2022", "98", "fait"), ("2024", "99", "fait"))),
             _c("EUR-04", "70 %", "de l'écart de richesse par habitant entre l'Europe et les États-Unis vient d'une "
                "productivité plus faible.", "Rapport Draghi, 2024"),
             _c("EUR-05", "1,9 % du PIB", "pour la défense : 57 Md€ en 2025 (2,05 % selon la définition de l'OTAN).",
                "OTAN, Eurostat, 2025"),
         ],
         graphiques=["EUR-01"]),
    dict(id="numerique", dossiers="15", nom="Numérique, culture et société",
         themes=["T17", "T60", "T18", "T24", "T59"],
         chiffres=[
             _c("NUM-02", "285,9 Md$", "d'investissement privé dans l'IA aux États-Unis en 2025, contre 20,9 en "
                "Europe et 12,4 en Chine.", "Stanford AI Index, 2026",
                comparaison=("Investissement privé dans l'IA, 2025", "Md$", ("États-Unis", "285,9", "fait"),
                             ("Europe", "20,9", "repere"), ("Chine", "12,4", "repere"))),
             _c("NUM-01", "Aucune", "entreprise européenne de plus de 100 Md€ n'a été créée à partir de rien en "
                "cinquante ans ; les six géants américains de plus de 1 000 Md€, si.", "Rapport Draghi, 2024"),
             _c("NUM-04", "92 %", "de la capacité de production des semi-conducteurs les plus avancés était à Taïwan "
                "en 2019.", "BCG-SIA"),
             _c("REP-CULT-01", "0,6 % du PIB", "de dépense publique pour la culture en 2024, plus que la moyenne de "
                "l'UE (0,5 %) et que l'Allemagne (0,4 %).", "Eurostat, 2024"),
         ]),
    dict(id="cannes", dossiers="16", nom="Cannes, bilan et stature",
         themes=["T37", "T38", "T39", "T58", "T40", "T41"],
         chiffres=[
             _c("CAN-01", "−81,3 M€", "de dette pour la ville de Cannes entre fin 2013 et fin 2025.",
                "Comptes publics (DGFiP)",
                "La dette avait plus que doublé de 2001 à 2008, quand il était premier adjoint.",
                ("Baisse de la dette de la ville depuis fin 2013", "M€", ("À fin 2024", "76,1", "fait"),
                 ("À fin 2025", "81,3", "fait"))),
             _c("CAN-03", "−3,6 %", "sur les taux communaux d'impôts locaux en 2025, après onze ans sans hausse "
                "(2014-2024).", "Comptes publics (DGFiP)"),
             _c("CAN-02", "× 2,8", "pour l'épargne nette de la ville (moyennes 2011-2013 contre 2023-2025).",
                "Comptes publics (DGFiP)", "« Multipliée par dix » ne vaut qu'en partant de 2014, l'année la plus basse."),
             _c("CAN-05", "21,0 %", "de pauvreté à Cannes, contre 14,9 % en France métropolitaine.", "Insee, 2021"),
         ],
         graphiques=["CAN-01"]),
    dict(id="politique", dossiers="", nom="Positionnement politique",
         themes=["T31", "T32", "T33", "T34", "T35", "T36", "T47", "T43"]),
    dict(id="campagne", dossiers="", nom="Campagne, style et médias",
         themes=["T42", "T44", "T45", "T46", "T55", "T26", "T27", "T28", "T29", "T30"]),
]


class Erreur(Exception):
    pass


def _lire(p: Path) -> list[dict]:
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _plat(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace(FINE, " ").replace(INSECABLE, " "))


def _section(dossier: str, ident: str) -> str:
    """La section « ## ident — … » de analyse.md, espaces normalisés."""
    md = (VERIF / "themes" / dossier / "analyse.md").read_text(encoding="utf-8")
    m = re.search(rf"(?ms)^## {re.escape(ident)} .*?(?=^## |\Z)", md)
    return _plat(m.group(0)) if m else ""


def _nombres(s: str) -> list[str]:
    """Les nombres d'un texte, écrits à la française (« 3 484 », « 46,1 », « 0,71 »)."""
    return [n.strip() for n in re.findall(r"\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:,\d+)?", _plat(s))]


def _figure(texte: str, n: str) -> bool:
    return bool(re.search(rf"(?<![\d,]){re.escape(n)}(?!\d)(?!,\d)", texte))


def _insecables(s: str) -> str:
    """Espaces insécables dans les nombres et devant les unités (« 3 484 Md€ », « 46,1 % ») : rien ne se coupe."""
    return re.sub(r"(?<=\d) (?=\d{3}(?!\d)|%|€|Md|M€|\$|fois|juges|maires|réacteurs)", INSECABLE, s)


def _a_verifier(c: dict) -> list[str]:
    return _nombres(c["valeur"]) + _nombres(c["texte"]) + [l[1] for l in c.get("comparaison", {}).get("lignes", [])]


def _propre(c: dict) -> dict:
    return {**c, "valeur": _insecables(c["valeur"]), "texte": _insecables(c["texte"]),
            "attention": _insecables(c["attention"])}


def _reperes() -> dict[str, dict]:
    """Les repères (verification/reperes/) : texte de leur section d'analyse.md, question, lien vers la page Eurostat de
    leur première source, graphique (fichier, légende, chemin)."""
    from verification.reperes import CATALOGUE, DOSSIER, GRAPHIQUES as GR
    from verification.reperes.reperes import FIGURES as FIG, REPERES
    md = (DOSSIER / "analyse.md").read_text(encoding="utf-8")
    sources = {s["id_source"]: s for s in _lire(CATALOGUE)}
    premiere = {}
    for l in _lire(DOSSIER / "calculs" / "resultats.csv"):
        premiere.setdefault(l["repere"], l["sources"].split()[0])
    sortie = {}
    for i, r in REPERES.items():
        m = re.search(rf"(?ms)^## {re.escape(i)} .*?(?=^## |\Z)", md)
        s = sources.get(premiere.get(i, ""), {})
        code = re.search(r"/data/([^/?]+)", s.get("requete_api", "") or s.get("url", ""))
        lien = (f"https://ec.europa.eu/eurostat/databrowser/view/{code.group(1)}/default/table" if code
                else s.get("url", ""))
        sortie[i] = {"id": i, "texte": _plat(m.group(0)) if m else "", "question": r["question"], "lien": lien,
                     "graphique": (FIG[i][0], FIG[i][1], GR / FIG[i][0]) if i in FIG else None}
    return sortie


def construire() -> dict:
    """Les données du site ; arrête si un chiffre ou un graphique ne correspond plus à la vérification."""
    from moderation import reponses
    from verification.conclusions import FIGURES, LECTURE
    registre = {a["id"]: a for a in _lire(VERIF / "registre_affirmations.csv")}
    reperes = _reperes()
    try:
        from commentaires import acces
        base = (acces.lire().get("verification_url") or VERIFICATION_URL).rstrip("/")
    except Exception:  # noqa: BLE001 : configuration absente, l'adresse connue suffit
        base = VERIFICATION_URL
    lien = lambda a: f"{base}/lisnard/{a['dossier'].replace('_', '-')}.html#{a['id']}"  # noqa: E731

    err, vus, sortie = [], {}, []
    actifs = {i for i, t in reponses.lire_fichier()["themes"].items() if t["actif"] and i.startswith("T")}
    for g in GRANDS_THEMES:
        for t in g["themes"]:
            if t in vus:
                err.append(f"{t} est dans deux grands thèmes ({vus[t]}, {g['id']})")
            vus[t] = g["id"]
        chiffres = []
        dossiers = {d for d in os.listdir(VERIF / "themes") if d[:2] in g["dossiers"].split()}
        for c in g.get("chiffres", []):
            if c["affirmation"].startswith("REP-"):  # repère : pas une affirmation, pas de verdict
                r = reperes.get(c["affirmation"])
                if not r:
                    err.append(f"{g['id']} : {c['affirmation']} n'existe pas (verification/reperes/reperes.py)")
                    continue
                err += [f"{g['id']} : {r['id']}, le nombre {n} ne figure pas dans reperes/analyse.md"
                        for n in _a_verifier(c) if not _figure(r["texte"], n)]
                chiffres.append({**_propre(c), "lien": r["lien"], "question": r["question"]})
                continue
            a = registre.get(c["affirmation"])
            if not a:
                err.append(f"{g['id']} : {c['affirmation']} n'existe pas dans le registre")
                continue
            if a["verdict"] not in EXACTS:
                err.append(f"{g['id']} : {a['id']} est « {a['verdict']} », pas exact ou plutôt exact")
            texte = _section(a["dossier"], a["id"]) + " " + _plat(LECTURE.get(a["id"], {}).get("resume", ""))
            err += [f"{g['id']} : {a['id']}, le nombre {n} ne figure pas dans analyse.md" for n in _a_verifier(c)
                    if not _figure(texte, n)]
            chiffres.append({**_propre(c), "lien": lien(a)})
        graphiques = []
        for i in g.get("graphiques", []):
            if i.startswith("REP-"):
                r = reperes.get(i)
                if not r or not r["graphique"]:
                    err.append(f"{g['id']} : pas de graphique pour {i} (verification/reperes/reperes.py, FIGURES)")
                elif not r["graphique"][2].exists():
                    err.append(f"{g['id']} : graphique introuvable {r['graphique'][2]} (python -m verification reperes calculer)")
                else:
                    fichier, legende, chemin = r["graphique"]
                    graphiques.append({"fichier": fichier, "legende": legende, "lien": r["lien"], "chemin": chemin,
                                       "question": r["question"]})
                continue
            if i not in FIGURES or i not in registre:
                err.append(f"{g['id']} : pas de graphique pour {i} (verification/conclusions.py, FIGURES)")
                continue
            fichier, legende = FIGURES[i]
            chemin = VERIF / "themes" / registre[i]["dossier"] / "calculs" / "graphiques" / fichier
            if not chemin.exists():
                err.append(f"{g['id']} : graphique introuvable {chemin}")
                continue
            graphiques.append({"fichier": fichier, "legende": legende, "lien": lien(registre[i]), "chemin": chemin})
        a_eviter = [{"id": a["id"], "dit": a["citation"], "verdict": a["verdict"],
                     "verite": LECTURE.get(a["id"], {}).get("resume", ""), "lien": lien(a)}
                    for a in registre.values() if a["dossier"] in dossiers and a["verdict"] in A_EVITER]
        sortie.append({"id": g["id"], "nom": g["nom"], "themes": g["themes"], "chiffres": chiffres,
                       "graphiques": graphiques, "a_eviter": a_eviter})
    err += [f"{t} (reponses.xlsx) n'est dans aucun grand thème" for t in sorted(actifs - set(vus))]
    if err:
        raise Erreur("Argumentaire (moderation/argumentaire.py) :\n  " + "\n  ".join(err))
    return {"verification": base, "dossiers": sortie}


def ecrire(journal=print) -> None:
    """js/argumentaire.js et graphiques/ (copie des graphiques de la vérification)."""
    donnees = construire()
    shutil.rmtree(GRAPHIQUES, ignore_errors=True)
    GRAPHIQUES.mkdir(parents=True)
    n = 0
    for g in donnees["dossiers"]:
        for f in g["graphiques"]:
            shutil.copyfile(f.pop("chemin"), GRAPHIQUES / f["fichier"])
            n += 1
    JS.write_text(
        "// Écrit par moderation/argumentaire.py (« python -m moderation site deployer ») : ne pas modifier.\n"
        f"export const VERIFICATION = {json.dumps(donnees['verification'])};\n"
        f"export const DOSSIERS = {json.dumps(donnees['dossiers'], ensure_ascii=False, indent=1)};\n",
        encoding="utf-8", newline="\n")
    journal(f"   argumentaire : {len(donnees['dossiers'])} grands thèmes, "
            f"{sum(len(g['chiffres']) for g in donnees['dossiers'])} chiffres clés, {n} graphiques")
