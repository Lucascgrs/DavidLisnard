// Écrit par moderation/argumentaire.py (« python -m moderation site deployer ») : ne pas modifier.
export const VERIFICATION = "https://verification-politique.vercel.app";
export const DOSSIERS = [
 {
  "id": "dette",
  "nom": "Dette, dépenses et impôts",
  "themes": [
   "T1",
   "T2",
   "T6",
   "T25"
  ],
  "chiffres": [
   {
    "affirmation": "DETTE-05",
    "valeur": "3 484 Md€",
    "texte": "de dette publique au 3e trimestre 2025, soit 117,3 % du PIB.",
    "source": "Eurostat, 2025",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-05"
   },
   {
    "affirmation": "DETTE-06",
    "valeur": "+46,1 %",
    "texte": "de dette entre 2017 et 2024 (+1 043 Md€), quand le PIB n'a progressé que de 28,1 %.",
    "source": "Eurostat",
    "attention": "",
    "comparaison": {
     "titre": "Hausse de 2017 à 2024",
     "unite": "%",
     "lignes": [
      [
       "Dette publique",
       "46,1",
       "fait"
      ],
      [
       "PIB",
       "28,1",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-06"
   },
   {
    "affirmation": "DETTE-01",
    "valeur": "57 % du PIB",
    "texte": "de dépense publique en 2024. La France était 1re de l'Union européenne en 2022 (58,4 %) et 2023.",
    "source": "Eurostat, 2024",
    "attention": "Depuis 2024, la Finlande (57,9 %) est légèrement devant : ne pas dire « champion du monde ».",
    "comparaison": {
     "titre": "Dépense publique",
     "unite": "% du PIB",
     "lignes": [
      [
       "France, 2022",
       "58,4",
       "fait"
      ],
      [
       "France, 2024",
       "57,0",
       "fait"
      ],
      [
       "Finlande, 2024",
       "57,9",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-01"
   },
   {
    "affirmation": "DETTE-24",
    "valeur": "5,1 % du PIB",
    "texte": "de déficit public en 2025, contre 3,4 % en 2017.",
    "source": "Eurostat, 2025",
    "attention": "",
    "comparaison": {
     "titre": "Déficit public",
     "unite": "% du PIB",
     "lignes": [
      [
       "2017",
       "3,4",
       "repere"
      ],
      [
       "2025",
       "5,1",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-24"
   },
   {
    "affirmation": "DETTE-03",
    "valeur": "5,5 fois",
    "texte": "le budget de la Justice : c'est ce que coûtent les intérêts de la dette de l'État en 2026 (6,9 fois en comptant toutes les administrations).",
    "source": "Loi de finances 2026",
    "attention": "",
    "comparaison": {
     "titre": "Intérêts de la dette rapportés au budget de la Justice, 2026",
     "unite": "fois",
     "lignes": [
      [
       "Dette de l'État",
       "5,5",
       "fait"
      ],
      [
       "Toutes les administrations",
       "6,9",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-03"
   },
   {
    "affirmation": "DETTE-02",
    "valeur": "45,4 % du PIB",
    "texte": "de prélèvements obligatoires en 2022 : le taux le plus élevé de l'OCDE.",
    "source": "Insee, OCDE",
    "attention": "Depuis, le Danemark est repassé devant : dire « en 2022 ».",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-02"
   },
   {
    "affirmation": "DETTE-15",
    "valeur": "55 %",
    "texte": "des foyers ne paient pas l'impôt sur le revenu ; les 10 % les plus aisés en paient 76 %.",
    "source": "DGFiP, revenus 2023",
    "attention": "",
    "comparaison": {
     "titre": "Impôt sur le revenu (revenus 2023)",
     "unite": "%",
     "lignes": [
      [
       "Foyers non imposés",
       "55",
       "fait"
      ],
      [
       "Part payée par les 10 % les plus aisés",
       "76",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-15"
   }
  ],
  "graphiques": [
   {
    "fichier": "charge_dette_2026.png",
    "legende": "Intérêts de la dette et grandes missions de l'État en 2026.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-03"
   },
   {
    "fichier": "deficit_2012_2025.png",
    "legende": "Déficit public de la France en % du PIB, 2012-2025.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-24"
   },
   {
    "fichier": "dette_par_seconde.png",
    "legende": "Hausse de la dette publique, en euros par seconde, chaque année depuis 2017.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-23"
   }
  ],
  "a_eviter": [
   {
    "id": "DETTE-04",
    "dit": "la charge de la dette atteint 66 milliards d'euros, et devient le premier poste de dépense de l'Etat, devant l'Education nationale et la Défense",
    "verdict": "trompeur",
    "verite": "66 Md€ est la charge de toutes les administrations. Celle de l'État (54,2 Md€ en 2025) restait derrière l'Enseignement scolaire ; la phrase ne devient vraie qu'avec le budget 2027.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-04"
   },
   {
    "id": "DETTE-07",
    "dit": "Si nous nous étions contentés de suivre la trajectoire moyenne de la zone euro, nous aurions aujourd'hui 400 milliards de dette en moins et des charges d'intérêts divisées par deux",
    "verdict": "trompeur",
    "verite": "Les 400 Md€ de dette en moins sont justes (environ 430 Md€). Mais cela fait 13 % de la dette : les intérêts baisseraient d'environ 13 %, pas de moitié.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-07"
   },
   {
    "id": "DETTE-09",
    "dit": "un déficit public de 170 milliards en 2024 […] Ce déficit représente 37,8 % de nos recettes publiques",
    "verdict": "trompeur",
    "verite": "Le déficit de 170 Md€ est exact, mais il représente 11 % des recettes publiques. « 37,8 % » n'a de sens que pour l'État seul.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-09"
   },
   {
    "id": "DETTE-10",
    "dit": "950 milliards de dépenses sociales […] c'est le record absolu du monde par rapport à la population",
    "verdict": "faux",
    "verite": "Le montant est juste et la France est en tête en % du PIB. Mais « par rapport à la population », c'est-à-dire par habitant, elle n'est que 8e en Europe et dans l'OCDE.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-10"
   },
   {
    "id": "DETTE-12",
    "dit": "un taux de prélèvements sur les entreprises de 13,2 % du PIB, contre 7,3 % dans la zone euro ! […] l'écart avec les pays de la zone euro […] était de 148 milliards en 2021",
    "verdict": "trompeur",
    "verite": "Le niveau français est juste (12,6 % du PIB). Mais le « 7,3 % » de la zone euro vient d'une tribune de l'iFRAP sans méthode publiée : l'Allemagne seule est à 9,3 %.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-12"
   },
   {
    "id": "DETTE-14",
    "dit": "la France se retrouve sur la première marche du podium des pays qui prélèvent le plus sur le salarié moyen qui ne touche que 46 euros sur les 100 versés par son employeur",
    "verdict": "faux",
    "verite": "La France est 3e de l'OCDE, derrière la Belgique et l'Allemagne, pas première.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-14"
   },
   {
    "id": "DETTE-18",
    "dit": "60% du prix du carburant vient de la fiscalité qui est la plus élevée du monde",
    "verdict": "faux",
    "verite": "Début mai 2026, les taxes pesaient 50 % du prix de l'essence et 45 % du gazole. La France est 9e de l'UE pour l'essence, pas première.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-18"
   },
   {
    "id": "DETTE-23",
    "dit": "Les intérêts de la dette, donc, qui dépasseront les 70 milliards d'euros cette année, avec une dette publique qui augmente de 8 650 euros par seconde, Ce qui nous fait 520 000 euros par minute, ce qui nous fait 31 200 000 euros par heure […] puisque par jour c'est 748 millions d'euros.",
    "verdict": "trompeur",
    "verite": "La dette a augmenté de 5 652 € par seconde sur les douze derniers mois connus, pas de 8 650 € : ce rythme n'a été atteint qu'en 2020, l'année du Covid. Les intérêts dépassent bien 70 Md€ pour l'ensemble des administrations.",
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-23"
   }
  ]
 },
 {
  "id": "economie",
  "nom": "Économie, travail et industrie",
  "themes": [
   "T3",
   "T5",
   "T20",
   "T51",
   "T57"
  ],
  "chiffres": [
   {
    "affirmation": "ECO-04",
    "valeur": "18,8 %",
    "texte": "de chômage chez les 15-24 ans en France, contre 6,6 % en Allemagne et 14,7 % dans la zone euro.",
    "source": "Eurostat, 2024",
    "attention": "",
    "comparaison": {
     "titre": "Chômage des 15-24 ans, 2024",
     "unite": "%",
     "lignes": [
      [
       "France",
       "18,8",
       "fait"
      ],
      [
       "Zone euro",
       "14,7",
       "repere"
      ],
      [
       "Allemagne",
       "6,6",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-04"
   },
   {
    "affirmation": "ECO-06",
    "valeur": "−0,4 %",
    "texte": "d'activité en neuf mois : le PIB a reculé de 0,2 % au 1er trimestre 2026, stagné au 2e et reculé de 0,2 % au 3e.",
    "source": "Eurostat, 2026",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-06"
   },
   {
    "affirmation": "ECO-02",
    "valeur": "10,2 % du PIB",
    "texte": "pour l'industrie manufacturière en 2024 : 5e part la plus faible de l'Union européenne (Italie : 15,0 %).",
    "source": "Eurostat, 2024",
    "attention": "L'Espagne est à 10,8 %, presque comme la France.",
    "comparaison": {
     "titre": "Industrie manufacturière, 2024",
     "unite": "% du PIB",
     "lignes": [
      [
       "France",
       "10,2",
       "fait"
      ],
      [
       "Espagne",
       "10,8",
       "repere"
      ],
      [
       "Italie",
       "15,0",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-02"
   },
   {
    "affirmation": "DETTE-13",
    "valeur": "3,3 % du PIB",
    "texte": "d'impôts de production payés par les seules sociétés en 2022, plus du double de la zone euro (1,5 %).",
    "source": "Eurostat, Fipeco",
    "attention": "",
    "comparaison": {
     "titre": "Impôts de production des sociétés",
     "unite": "% du PIB",
     "lignes": [
      [
       "France (2022)",
       "3,3",
       "fait"
      ],
      [
       "Zone euro",
       "1,5",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-13"
   },
   {
    "affirmation": "DETTE-25",
    "valeur": "9,2 %",
    "texte": "de CSG sur les salaires, plus que sur les retraites (8,3 % au plus) et le chômage (6,2 %) : on paie plus de CSG en travaillant.",
    "source": "Service-public.fr, 2026",
    "attention": "",
    "comparaison": {
     "titre": "Taux de CSG en 2026",
     "unite": "%",
     "lignes": [
      [
       "Salaires",
       "9,2",
       "fait"
      ],
      [
       "Retraites, taux normal",
       "8,3",
       "repere"
      ],
      [
       "Chômage, taux normal",
       "6,2",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-25"
   },
   {
    "affirmation": "REP-TRA-01",
    "valeur": "61,7 %",
    "texte": "des 55-64 ans ont un emploi en 2025, contre 66,4 % dans l'UE et 75,3 % en Allemagne : moins d'actifs, c'est moins de cotisations pour les retraites.",
    "source": "Eurostat, 2025",
    "attention": "",
    "comparaison": {
     "titre": "Taux d'emploi des 55-64 ans, 2025",
     "unite": "%",
     "lignes": [
      [
       "France",
       "61,7",
       "fait"
      ],
      [
       "UE à 27",
       "66,4",
       "repere"
      ],
      [
       "Allemagne",
       "75,3",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/lfsi_emp_a/default/table",
    "question": "« Travailler plus, c'est pour le MEDEF » ; « Qui va embaucher les seniors ? »"
   }
  ],
  "graphiques": [
   {
    "fichier": "emploi_seniors.png",
    "legende": "Taux d'emploi des 55-64 ans : France, Allemagne et Union européenne.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/lfsi_emp_a/default/table",
    "question": "« Travailler plus, c'est pour le MEDEF » ; « Qui va embaucher les seniors ? »"
   },
   {
    "fichier": "pib_trimestriel_2023_2026.png",
    "legende": "Croissance du PIB français, trimestre par trimestre, depuis 2023.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-06"
   },
   {
    "fichier": "industrie_manufacturiere_4_pays.png",
    "legende": "Poids de l'industrie manufacturière : France, Espagne, Italie, Allemagne, 2000-2025.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-07"
   },
   {
    "fichier": "productivite_2010_2024.png",
    "legende": "Productivité horaire depuis 2010.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-03"
   }
  ],
  "a_eviter": [
   {
    "id": "ECO-03",
    "dit": "Les chiffres sont là : de 2010 à 2023, la productivité du travail a progressé de 22% aux États-Unis et de 5% en Europe.",
    "verdict": "faux",
    "verite": "Selon l'OCDE : +14,1 % aux États-Unis et +9,1 % dans la zone euro. Son « 5 % » est en fait celui de la France. Le décrochage existe, mais pas dans ces proportions.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-03"
   },
   {
    "id": "ECO-05",
    "dit": "Celle de la recherche publique : la France y consacre 2,2 % du PIB contre 3,1 % en Allemagne et 3,5 % aux États-Unis",
    "verdict": "trompeur",
    "verite": "Ses chiffres sont ceux de la recherche totale, entreprises comprises. Pour la seule recherche publique, la France dépense un peu plus que les États-Unis.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-05"
   },
   {
    "id": "ECO-07",
    "dit": "Et on vient de passer derrière l'Espagne en industrie manufacturier.",
    "verdict": "trompeur",
    "verite": "La France est bien derrière l'Espagne pour le poids de l'industrie (11,2 % contre 11,7 %), mais c'est le cas chaque année depuis 2000 : rien de récent.",
    "lien": "https://verification-politique.vercel.app/lisnard/06-economie-travail.html#ECO-07"
   }
  ]
 },
 {
  "id": "etat",
  "nom": "État, bureaucratie et collectivités",
  "themes": [
   "T4",
   "T52",
   "T53"
  ],
  "chiffres": [
   {
    "affirmation": "BUR-03",
    "valeur": "21,4 %",
    "texte": "des emplois sont publics en France, contre 11,6 % en Allemagne.",
    "source": "OCDE, 2021",
    "attention": "En Allemagne, hôpitaux, crèches et services sociaux sont souvent gérés par des associations : l'écart ne mesure pas à lui seul la bureaucratie.",
    "comparaison": {
     "titre": "Emploi public dans l'emploi total, 2021",
     "unite": "%",
     "lignes": [
      [
       "France",
       "21,4",
       "fait"
      ],
      [
       "Allemagne",
       "11,6",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/04-bureaucratie-etat.html#BUR-03"
   },
   {
    "affirmation": "DEC-01",
    "valeur": "62,5 Md€",
    "texte": "de dotations retirées aux communes et intercommunalités depuis 2014 (cumul à fin 2025).",
    "source": "Lois de finances, DGCL",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/05-decentralisation.html#DEC-01"
   },
   {
    "affirmation": "DEC-02",
    "valeur": "9,0 % du PIB",
    "texte": "pour la dette de toutes les collectivités locales fin 2024 : l'essentiel de la dette publique est celle de l'État.",
    "source": "Eurostat, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/05-decentralisation.html#DEC-02"
   },
   {
    "affirmation": "INS-01",
    "valeur": "40 maires",
    "texte": "démissionnent chaque mois depuis 2020 : 3,2 fois plus que sur le mandat 2008-2014.",
    "source": "Étude AMF-Cevipof, 2025",
    "attention": "L'étude est publiée par l'AMF, que David Lisnard présidait (données du ministère de l'Intérieur).",
    "lien": "https://verification-politique.vercel.app/lisnard/14-institutions.html#INS-01"
   }
  ],
  "graphiques": [
   {
    "fichier": "investissement_public_local.png",
    "legende": "Part des collectivités dans l'investissement public, 1995-2025.",
    "lien": "https://verification-politique.vercel.app/lisnard/05-decentralisation.html#DEC-04"
   }
  ],
  "a_eviter": [
   {
    "id": "BUR-01",
    "dit": "On recense 1 153 organismes publics, pour 100 milliards d’euros de fonctionnement et 500 000 recrutements supplémentaires.",
    "verdict": "trompeur",
    "verite": "Le décompte est exact. Mais ces organismes n'ont pas été créés récemment, les 480 000 emplois sont un stock et non des recrutements, et le fonctionnement pèse 27,5 Md€, pas 100.",
    "lien": "https://verification-politique.vercel.app/lisnard/04-bureaucratie-etat.html#BUR-01"
   },
   {
    "id": "DEC-03",
    "dit": "le total des dépenses des services publics décentralisés (les dépenses des collectivités) est de 11 % de la richesse produite, contre une moyenne européenne de presque 20 %.",
    "verdict": "trompeur",
    "verite": "Les collectivités françaises dépensent autant que la moyenne des administrations locales de l'UE. Les « presque 20 % » ajoutent les Länder et les régions autonomes, qui sont des États fédérés.",
    "lien": "https://verification-politique.vercel.app/lisnard/05-decentralisation.html#DEC-03"
   },
   {
    "id": "DEC-04",
    "dit": "ce sont des prélèvements qui sont donc des dégradations des comptes des collectivités qui vont être neutres à minima dans les comptes publics mais qui en fait réduisent la capacité d'investissement des collectivités qui représentent 70% de l'investissement public.",
    "verdict": "trompeur",
    "verite": "Les collectivités font un peu plus de la moitié de l'investissement public (53,5 % en 2025, 58,2 % hors défense), bien plus que dans la moyenne de l'UE, mais pas 70 %.",
    "lien": "https://verification-politique.vercel.app/lisnard/05-decentralisation.html#DEC-04"
   }
  ]
 },
 {
  "id": "retraites",
  "nom": "Retraites",
  "themes": [
   "T8",
   "T9",
   "T49"
  ],
  "chiffres": [
   {
    "affirmation": "RET-06",
    "valeur": "426,7 Md€",
    "texte": "de retraites versées en 2024 : 25,5 % de toute la dépense publique. La France est 4e de l'Union européenne pour leur poids dans le PIB.",
    "source": "Eurostat, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-06"
   },
   {
    "affirmation": "DETTE-25",
    "valeur": "6,6 %",
    "texte": "de CSG au taux médian des retraités, contre 9,2 % sur les salaires : David Lisnard propose d'aligner les actifs sur ce taux.",
    "source": "Service-public.fr, 2026",
    "attention": "",
    "comparaison": {
     "titre": "Taux de CSG en 2026",
     "unite": "%",
     "lignes": [
      [
       "Salaires",
       "9,2",
       "repere"
      ],
      [
       "Retraites, taux normal",
       "8,3",
       "repere"
      ],
      [
       "Retraites, taux médian",
       "6,6",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/01-dette-depense-fiscalite.html#DETTE-25"
   },
   {
    "affirmation": "REP-RET-01",
    "valeur": "97 %",
    "texte": "du revenu médian des moins de 65 ans : c'est celui des 65 ans et plus en 2025 (UE : 91 %, Allemagne : 83 %). La France est 5e de l'Union.",
    "source": "Eurostat, 2025",
    "attention": "",
    "comparaison": {
     "titre": "Revenu médian des 65 ans et plus, en % de celui des moins de 65 ans, 2025",
     "unite": "%",
     "lignes": [
      [
       "France",
       "97",
       "fait"
      ],
      [
       "UE à 27",
       "91",
       "repere"
      ],
      [
       "Allemagne",
       "83",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/ilc_pnp2/default/table",
    "question": "« Il s'attaque aux retraités, qui ont déjà du mal à vivre »"
   },
   {
    "affirmation": "REP-RET-02",
    "valeur": "11,6 %",
    "texte": "des 65 ans et plus vivent sous le seuil de pauvreté en 2025, contre 16,3 % de l'ensemble des Français et 22,8 % des enfants.",
    "source": "Eurostat, 2025",
    "attention": "Les petites pensions existent : ne pas dire que tous les retraités sont aisés.",
    "comparaison": {
     "titre": "Taux de pauvreté par âge, 2025",
     "unite": "%",
     "lignes": [
      [
       "Moins de 18 ans",
       "22,8",
       "repere"
      ],
      [
       "Ensemble",
       "16,3",
       "repere"
      ],
      [
       "65 ans et plus",
       "11,6",
       "fait"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table",
    "question": "« Les retraités crèvent de faim » ; « Il veut supprimer les aides des plus pauvres »"
   }
  ],
  "graphiques": [
   {
    "fichier": "pauvrete_par_age.png",
    "legende": "Taux de pauvreté par âge : France et Union européenne.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table",
    "question": "« Les retraités crèvent de faim » ; « Il veut supprimer les aides des plus pauvres »"
   },
   {
    "fichier": "retraites_ue_2024.png",
    "legende": "Dépenses de retraite (vieillesse et réversion) en % du PIB, pays de l'UE, 2024.",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-06"
   }
  ],
  "a_eviter": [
   {
    "id": "RET-01",
    "dit": "Toujours selon l’institut Molinari, « le vrai déséquilibre des retraites est de 2,8 % en 2020, bien au-delà du déficit mis en avant par le COR (0,6 %) »",
    "verdict": "trompeur",
    "verite": "Ce « vrai déficit » repose sur une convention comptable que la Cour des comptes ne retient pas. Elle prévoit un déficit de 6,6 Md€ en 2025, environ 0,2 % du PIB.",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-01"
   },
   {
    "id": "RET-03",
    "dit": "cette personne au SMIC qui cotise 10%, au bout de 40 ans pouvait bénéficier d'un capital de plus de 320 000 euros",
    "verdict": "trompeur",
    "verite": "Il faut 5,8 % de rendement par an pendant 40 ans, sans aucun frais. Au rendement de l'Erafp, on obtient environ 243 000 €. Et 320 000 € dans 40 ans valent environ 145 000 € d'aujourd'hui.",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-03"
   },
   {
    "id": "RET-04",
    "dit": "le livre cite le rendement moyen de 5,4 % par an des placements de l’Erafp depuis 2006",
    "verdict": "faux",
    "verite": "Le rapport annuel de l'Erafp donne 4,7 % par an depuis 2006 (4,3 % un an plus tôt), pas 5,4 %.",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-04"
   },
   {
    "id": "RET-05",
    "dit": "En ce jour de grève de la SNCF, rappelons que le montant de son régime spécial des retraites, à 5,5 milliards d’euros, représente à lui seul une grosse moitié de tout le budget de la Justice",
    "verdict": "trompeur",
    "verite": "5,5 Md€ serait le total des pensions, financé en partie par les cotisations. Ce que paie le contribuable est la subvention de l'État : 3,2 Md€, soit 31 % du budget de la Justice.",
    "lien": "https://verification-politique.vercel.app/lisnard/09-retraites.html#RET-05"
   }
  ]
 },
 {
  "id": "securite",
  "nom": "Sécurité et justice",
  "themes": [
   "T12"
  ],
  "chiffres": [
   {
    "affirmation": "SECU-04",
    "valeur": "11,6 juges",
    "texte": "pour 100 000 habitants en France, deux fois moins que la médiane de l'Union européenne (23,4).",
    "source": "Conseil de l'Europe (CEPEJ), 2024",
    "attention": "",
    "comparaison": {
     "titre": "Juges professionnels pour 100 000 habitants, 2024",
     "unite": "",
     "lignes": [
      [
       "France",
       "11,6",
       "fait"
      ],
      [
       "Médiane de l'UE",
       "23,4",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-04"
   },
   {
    "affirmation": "SECU-01",
    "valeur": "+14,7 %",
    "texte": "d'homicides enregistrés entre 2017 et 2022.",
    "source": "Ministère de l'Intérieur (SSMSI)",
    "attention": "La hausse des violences (+44 %) vient aux trois quarts des violences intrafamiliales, bien plus signalées qu'avant : ne pas la présenter comme une explosion de la délinquance de rue.",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-01"
   },
   {
    "affirmation": "SECU-05",
    "valeur": "11 à 13 %",
    "texte": "des communes seulement ont une police municipale.",
    "source": "Ministère de l'Intérieur, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-05"
   },
   {
    "affirmation": "SECU-06",
    "valeur": "3,5 Md€",
    "texte": "par an : chiffre d'affaires du narcotrafic en France, en fourchette basse.",
    "source": "Sénat",
    "attention": "Ne pas reprendre « 8 milliards » : ce chiffre n'a pas de source publique.",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-06"
   }
  ],
  "graphiques": [
   {
    "fichier": "violences_2016_2025.png",
    "legende": "Violences et homicides enregistrés, base 100 en 2017.",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-01"
   }
  ],
  "a_eviter": [
   {
    "id": "SECU-02",
    "dit": "Avec ce paradoxe d’une surpopulation carcérale et d’un sous-taux d’incarcération par rapport aux autres pays, conséquence du manque de 20 000 places.",
    "verdict": "trompeur",
    "verite": "Il manque bien plus de 20 000 places. Mais la France n'incarcère pas moins qu'ailleurs : son taux de détention est au-dessus de la médiane européenne.",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-02"
   },
   {
    "id": "SECU-03",
    "dit": "Que la justice a adapté sa doctrine à sa pénurie de moyens : il avance que 40 % des peines d’emprisonnement ne sont pas exécutées au bout de six mois.",
    "verdict": "trompeur",
    "verite": "42 % des peines ne sont pas exécutées le jour du jugement, mais 21 % un an après et 10 % cinq ans après. Son chiffre décrit le jour du jugement, pas « six mois ».",
    "lien": "https://verification-politique.vercel.app/lisnard/02-securite-justice.html#SECU-03"
   }
  ]
 },
 {
  "id": "immigration",
  "nom": "Immigration et identité",
  "themes": [
   "T11",
   "T56"
  ],
  "chiffres": [
   {
    "affirmation": "IMMI-01",
    "valeur": "13,5 %",
    "texte": "seulement des premiers titres de séjour de 2025 sont délivrés pour travailler.",
    "source": "Eurostat (ministère de l'Intérieur), 2025",
    "attention": "Le premier motif est les études (31 %), devant la famille (24 %).",
    "comparaison": {
     "titre": "Premiers titres de séjour de 2025, par motif",
     "unite": "%",
     "lignes": [
      [
       "Travail",
       "13,5",
       "fait"
      ],
      [
       "Famille",
       "24",
       "repere"
      ],
      [
       "Études",
       "31",
       "repere"
      ],
      [
       "Humanitaire et divers",
       "31",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/03-immigration-identite.html#IMMI-01"
   },
   {
    "affirmation": "IMMI-04",
    "valeur": "1 387 M€",
    "texte": "pour l'Aide médicale d'État en 2024, pour 465 208 bénéficiaires.",
    "source": "Sénat, 2025",
    "attention": "« Deux fois plus qu'il y a quinze ans » n'est pas vérifié : +70 % en dix ans.",
    "lien": "https://verification-politique.vercel.app/lisnard/03-immigration-identite.html#IMMI-04"
   }
  ],
  "graphiques": [
   {
    "fichier": "premiers_titres_motifs.png",
    "legende": "Premiers titres de séjour délivrés, par motif.",
    "lien": "https://verification-politique.vercel.app/lisnard/03-immigration-identite.html#IMMI-01"
   }
  ],
  "a_eviter": [
   {
    "id": "IMMI-03",
    "dit": "Cette faillite, nous la constatons depuis plusieurs années au travers du taux d’exécution des OQTF, inférieur de plus de 35 points à la moyenne européenne",
    "verdict": "faux",
    "verite": "Le taux d'exécution est bien très faible (7,5 à 13,8 % selon l'année). Mais l'écart avec l'Europe est de 14 à 26 points, jamais 35.",
    "lien": "https://verification-politique.vercel.app/lisnard/03-immigration-identite.html#IMMI-03"
   }
  ]
 },
 {
  "id": "social",
  "nom": "Santé, école et protection sociale",
  "themes": [
   "T7",
   "T50",
   "T13",
   "T21",
   "T22"
  ],
  "chiffres": [
   {
    "affirmation": "REP-SANTE-01",
    "valeur": "10,2 %",
    "texte": "des dépenses de santé restent à la charge directe des ménages en 2024, contre 15,1 % en moyenne dans l'UE : 3e plus bas de l'Union.",
    "source": "Eurostat, 2024",
    "attention": "",
    "comparaison": {
     "titre": "Reste à charge des ménages, 2024",
     "unite": "% des dépenses de santé",
     "lignes": [
      [
       "France",
       "10,2",
       "fait"
      ],
      [
       "Allemagne",
       "11,1",
       "repere"
      ],
      [
       "UE à 27",
       "15,1",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/hlth_sha11_hf/default/table",
    "question": "« On devra payer pour se soigner »"
   },
   {
    "affirmation": "REP-SANTE-02",
    "valeur": "11,3 % du PIB",
    "texte": "de dépenses de santé en 2024 : 3e de l'Union européenne, dont la moyenne est de 10,2 %.",
    "source": "Eurostat, 2024",
    "attention": "Le problème est l'organisation plus que le montant.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/hlth_sha11_hf/default/table",
    "question": "« Il va casser l'hôpital » ; « L'hôpital manque de moyens »"
   },
   {
    "affirmation": "REP-SANTE-03",
    "valeur": "393,9",
    "texte": "médecins en exercice pour 100 000 habitants en 2024, contre 475,4 en Allemagne : la France est 17e sur 26.",
    "source": "Eurostat, 2024",
    "attention": "Le manque est réel : c'est un argument pour former beaucoup plus de médecins.",
    "comparaison": {
     "titre": "Médecins pour 100 000 habitants, 2024",
     "unite": "",
     "lignes": [
      [
       "France",
       "393,9",
       "fait"
      ],
      [
       "Espagne",
       "463,8",
       "repere"
      ],
      [
       "Allemagne",
       "475,4",
       "repere"
      ],
      [
       "Italie",
       "575,4",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/hlth_rs_prs2/default/table",
    "question": "« Et les déserts médicaux ? » ; « Pourquoi ne pas former plus de médecins ? »"
   },
   {
    "affirmation": "REP-SOC-01",
    "valeur": "23,7 % du PIB",
    "texte": "de dépenses publiques de protection sociale (hors santé) en 2024 : 2e de l'Union européenne, dont la moyenne est de 19,5 %.",
    "source": "Eurostat, 2024",
    "attention": "",
    "comparaison": {
     "titre": "Protection sociale, 2024",
     "unite": "% du PIB",
     "lignes": [
      [
       "France",
       "23,7",
       "fait"
      ],
      [
       "Allemagne",
       "20,4",
       "repere"
      ],
      [
       "UE à 27",
       "19,5",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table",
    "question": "« Il va casser la Sécu et la protection sociale »"
   },
   {
    "affirmation": "REP-SOC-02",
    "valeur": "−10,2 points",
    "texte": "de pauvreté grâce aux transferts sociaux (de 26,5 % à 16,3 % en 2025), contre −8,1 points dans l'UE : la France redistribue déjà beaucoup.",
    "source": "Eurostat, 2025",
    "attention": "Après transferts, la pauvreté (16,3 %) est la même que la moyenne européenne : dépenser plus ne suffit pas.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/ilc_li10/default/table",
    "question": "« Son projet va creuser les inégalités »"
   },
   {
    "affirmation": "REP-ECOLE-01",
    "valeur": "5,1 % du PIB",
    "texte": "de dépense publique d'enseignement en 2024, plus que la moyenne de l'UE (4,7 %) et que l'Allemagne (4,5 %).",
    "source": "Eurostat, 2024",
    "attention": "",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table",
    "question": "« Il ne parle pas du manque de moyens de l'école »"
   },
   {
    "affirmation": "REP-ECOLE-02",
    "valeur": "17,9 élèves",
    "texte": "par enseignant en primaire en 2024, contre 13,3 dans l'UE (14,7 contre 11,7 au collège) : l'argent n'arrive pas assez dans les classes.",
    "source": "Eurostat, 2024",
    "attention": "",
    "comparaison": {
     "titre": "Élèves par enseignant en primaire, 2024",
     "unite": "",
     "lignes": [
      [
       "France",
       "17,9",
       "fait"
      ],
      [
       "Allemagne",
       "15,2",
       "repere"
      ],
      [
       "UE à 27",
       "13,3",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/educ_uoe_perp04/default/table",
    "question": "« Il ne parle pas du manque de profs »"
   }
  ],
  "graphiques": [
   {
    "fichier": "reste_a_charge_sante.png",
    "legende": "Reste à charge des ménages pour la santé, pays de l'UE.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/hlth_sha11_hf/default/table",
    "question": "« On devra payer pour se soigner »"
   },
   {
    "fichier": "protection_sociale_ue.png",
    "legende": "Dépense publique de protection sociale, pays de l'UE.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table",
    "question": "« Il va casser la Sécu et la protection sociale »"
   }
  ],
  "a_eviter": [
   {
    "id": "SANTE-01",
    "dit": "87 % du territoire manque de médecins",
    "verdict": "trompeur",
    "verite": "Selon la DREES, 18,2 % de la population vit en zone sous-dense en généralistes. Les 87 % viennent du zonage qui ouvre droit aux aides à l'installation, volontairement large.",
    "lien": "https://verification-politique.vercel.app/lisnard/07-sante-hopital.html#SANTE-01"
   },
   {
    "id": "SANTE-02",
    "dit": "Un tiers du personnel hospitalier n’est pas soignant",
    "verdict": "trompeur",
    "verite": "Les non-soignants sont 26,2 % du personnel, et les seuls administratifs 11,3 %. Le reste fait tourner l'hôpital : cuisine, entretien, biomédical, logistique.",
    "lien": "https://verification-politique.vercel.app/lisnard/07-sante-hopital.html#SANTE-02"
   },
   {
    "id": "SANTE-03",
    "dit": "Ce n’est pas une question de moyens – la France dépense plus que ses voisins.",
    "verdict": "trompeur",
    "verite": "La France dépense plus que la moyenne de l'UE, mais moins que l'Allemagne. L'écart avec la moyenne est d'environ 34 Md€, pas 60.",
    "lien": "https://verification-politique.vercel.app/lisnard/07-sante-hopital.html#SANTE-03"
   },
   {
    "id": "SANTE-04",
    "dit": "3,2 médecins pour 1000 habitants (26e rang de l'OCDE), 44 % des médecins âgés de 55 ans et plus, seulement 9,5 nouveaux diplômés pour 100 000 habitants (30e sur 36 pays)",
    "verdict": "trompeur",
    "verite": "Ses chiffres datent de 2018-2019. En 2023, la France compte 3,9 médecins pour 1 000 habitants, au niveau de la médiane. Le faible nombre de nouveaux diplômés, lui, reste vrai.",
    "lien": "https://verification-politique.vercel.app/lisnard/07-sante-hopital.html#SANTE-04"
   },
   {
    "id": "ECOLE-01",
    "dit": "On est les derniers au classement PISA dans l'Europe",
    "verdict": "faux",
    "verite": "À PISA 2022, la France est 15e sur 26 pays de l'UE, au niveau de la moyenne de l'OCDE. La baisse du niveau, elle, est bien réelle : 21 points perdus depuis 2018.",
    "lien": "https://verification-politique.vercel.app/lisnard/08-ecole.html#ECOLE-01"
   },
   {
    "id": "ECOLE-02",
    "dit": "On dépense 40 % de plus dans l'éducation qu'il y a vingt-cinq ans.",
    "verdict": "trompeur",
    "verite": "La dépense publique d'éducation a augmenté de 81 % en euros courants et de 23 % une fois l'inflation retirée, jamais de 40 %. En part du PIB, elle a baissé.",
    "lien": "https://verification-politique.vercel.app/lisnard/08-ecole.html#ECOLE-02"
   }
  ]
 },
 {
  "id": "logement",
  "nom": "Logement",
  "themes": [
   "T54"
  ],
  "chiffres": [
   {
    "affirmation": "LOG-01",
    "valeur": "258 600",
    "texte": "logements commencés en un an, contre plus de 500 000 par an de 1971 à 1975, avec 10 millions d'habitants de plus.",
    "source": "Ministère du Logement (SDES)",
    "attention": "",
    "comparaison": {
     "titre": "Logements commencés par an",
     "unite": "",
     "lignes": [
      [
       "Douze derniers mois",
       "258 600",
       "fait"
      ],
      [
       "1971-1975",
       "500 000",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/10-logement.html#LOG-01"
   },
   {
    "affirmation": "LOG-02",
    "valeur": "1,0 % du PIB",
    "texte": "de dépenses publiques pour le logement en 2024, le double de la moyenne européenne (0,5 %), pour une crise du logement sans précédent.",
    "source": "Eurostat, 2024",
    "attention": "",
    "comparaison": {
     "titre": "Dépenses publiques de logement, 2024",
     "unite": "% du PIB",
     "lignes": [
      [
       "France",
       "1,0",
       "fait"
      ],
      [
       "Union européenne",
       "0,5",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/10-logement.html#LOG-02"
   },
   {
    "affirmation": "LOG-03",
    "valeur": "6,0 %",
    "texte": "des recettes fiscales viennent de l'immobilier en France, contre 3,9 % dans l'OCDE.",
    "source": "OCDE, 2023",
    "attention": "",
    "comparaison": {
     "titre": "Fiscalité immobilière dans les recettes fiscales, 2023",
     "unite": "%",
     "lignes": [
      [
       "France",
       "6,0",
       "fait"
      ],
      [
       "OCDE",
       "3,9",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/10-logement.html#LOG-03"
   }
  ],
  "graphiques": [
   {
    "fichier": "logements_commences.png",
    "legende": "Logements commencés par an.",
    "lien": "https://verification-politique.vercel.app/lisnard/10-logement.html#LOG-01"
   }
  ],
  "a_eviter": []
 },
 {
  "id": "energie",
  "nom": "Énergie, écologie et agriculture",
  "themes": [
   "T23",
   "T14",
   "T15"
  ],
  "chiffres": [
   {
    "affirmation": "REP-NRJ-01",
    "valeur": "24,9 centimes",
    "texte": "le kWh d'électricité pour les ménages français au 1er semestre 2026, contre 28,3 en moyenne dans l'UE et 36,2 en Allemagne.",
    "source": "Eurostat, 2026",
    "attention": "",
    "comparaison": {
     "titre": "Prix de l'électricité des ménages, 1er semestre 2026",
     "unite": "centimes/kWh",
     "lignes": [
      [
       "France",
       "24,9",
       "fait"
      ],
      [
       "UE à 27",
       "28,3",
       "repere"
      ],
      [
       "Allemagne",
       "36,2",
       "repere"
      ]
     ]
    },
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table",
    "question": "« Le prix de l'électricité va encore exploser »"
   },
   {
    "affirmation": "NRJ-02",
    "valeur": "93,9 %",
    "texte": "de l'électricité produite en France en 2024 est décarbonée (nucléaire et renouvelables).",
    "source": "Eurostat, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-02"
   },
   {
    "affirmation": "NRJ-03",
    "valeur": "0,71 %",
    "texte": "des émissions mondiales de CO2 viennent de la France (1,03 % en comptant ce qu'elle importe).",
    "source": "Global Carbon Project",
    "attention": "",
    "comparaison": {
     "titre": "Poids de la France dans le monde",
     "unite": "%",
     "lignes": [
      [
       "Émissions de CO2",
       "0,71",
       "fait"
      ],
      [
       "Émissions, importations comprises",
       "1,03",
       "fait"
      ],
      [
       "PIB, en pouvoir d'achat",
       "2,17",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-03"
   },
   {
    "affirmation": "NRJ-10",
    "valeur": "14 réacteurs",
    "texte": "nucléaires devaient être arrêtés d'ici 2035 selon la programmation de l'énergie d'avril 2020.",
    "source": "Programmation pluriannuelle de l'énergie, 2020",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-10"
   },
   {
    "affirmation": "NRJ-06",
    "valeur": "30,85 €/MWh",
    "texte": "de taxe (accise) sur l'électricité des ménages français, contre 20,50 € pour les ménages allemands.",
    "source": "DGFiP, loi allemande, 2026",
    "attention": "Ne pas comparer avec les 0,50 € de l'industrie allemande : ce ne sont pas les mêmes consommateurs.",
    "comparaison": {
     "titre": "Accise sur l'électricité des ménages",
     "unite": "€/MWh",
     "lignes": [
      [
       "France",
       "30,85",
       "fait"
      ],
      [
       "Allemagne",
       "20,50",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-06"
   },
   {
    "affirmation": "NRJ-11",
    "valeur": "37 Md€",
    "texte": "rien que pour raccorder les éoliennes en mer prévues d'ici 2039 (47 Md€ avec les suivantes).",
    "source": "RTE, 2025",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-11"
   },
   {
    "affirmation": "AGRI-02",
    "valeur": "× 2,7",
    "texte": "pour les importations agricoles et alimentaires entre 2000 et 2022 (de 27,9 à 75,0 Md€).",
    "source": "Eurostat (Douanes)",
    "attention": "En euros courants : une partie de la hausse vient des prix.",
    "lien": "https://verification-politique.vercel.app/lisnard/12-agriculture.html#AGRI-02"
   },
   {
    "affirmation": "AGRI-01",
    "valeur": "+0,2 Md€",
    "texte": "seulement d'excédent agroalimentaire en 2025, au bord du déficit.",
    "source": "Douanes, Trésor, 2025",
    "attention": "Il ne devient négatif qu'en comptant les produits de la mer.",
    "lien": "https://verification-politique.vercel.app/lisnard/12-agriculture.html#AGRI-01"
   }
  ],
  "graphiques": [
   {
    "fichier": "prix_electricite_menages.png",
    "legende": "Prix de l'électricité des ménages, pays de l'UE.",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table",
    "question": "« Le prix de l'électricité va encore exploser »"
   },
   {
    "fichier": "solde_agroalimentaire.png",
    "legende": "Solde des échanges agricoles et agroalimentaires.",
    "lien": "https://verification-politique.vercel.app/lisnard/12-agriculture.html#AGRI-01"
   },
   {
    "fichier": "prix_electricite_entreprises.png",
    "legende": "Prix de l'électricité des entreprises françaises en 2024, selon leur consommation.",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-05"
   }
  ],
  "a_eviter": [
   {
    "id": "NRJ-05",
    "dit": "Entre 2021 et 2024, le prix de l’électricité pour les entreprises a augmenté de 67 % malgré les aides, et le prix industriel final atteint 165 €/MWh contre 73 €/MWh aux États-Unis.",
    "verdict": "trompeur",
    "verite": "165 €/MWh est la moyenne de toutes les entreprises françaises, petites comprises. Les grands industriels paient 78 à 79 €/MWh, à peu près comme l'industrie américaine.",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-05"
   },
   {
    "id": "NRJ-09",
    "dit": "les DPE appliquent un malus injustifié de 230 % à l’électricité",
    "verdict": "trompeur",
    "verite": "Un coefficient de 2,3 signifie 130 % de plus, pas 230 %. Il traduisait le rendement des centrales, et a été abaissé à 1,9 en 2026.",
    "lien": "https://verification-politique.vercel.app/lisnard/11-energie.html#NRJ-09"
   },
   {
    "id": "AGRI-04",
    "dit": "Juste, il y a 7 fois plus de suicides chez les agriculteurs que la moyenne des Français.",
    "verdict": "faux",
    "verite": "La surmortalité par suicide des exploitants est réelle et grave, mais elle est de 12 à 28 % au-dessus de la population générale : 1,1 à 1,3 fois, pas 7 fois.",
    "lien": "https://verification-politique.vercel.app/lisnard/12-agriculture.html#AGRI-04"
   },
   {
    "id": "AGRI-05",
    "dit": "On a presque 40% des agriculteurs qui sont en dessous du seuil de pauvreté.",
    "verdict": "faux",
    "verite": "17,7 % des exploitants vivaient sous le seuil de pauvreté en 2020, contre 14,4 % pour l'ensemble de la population.",
    "lien": "https://verification-politique.vercel.app/lisnard/12-agriculture.html#AGRI-05"
   }
  ]
 },
 {
  "id": "europe",
  "nom": "Europe, monde et institutions",
  "themes": [
   "T10",
   "T19",
   "T16",
   "T48"
  ],
  "chiffres": [
   {
    "affirmation": "EUR-01",
    "valeur": "98",
    "texte": "en 2022 : le PIB par habitant de la France (en pouvoir d'achat) passe sous la moyenne de l'Union (100), pour la première fois depuis 1995. Il était à 116 à 118 à la fin des années 1990.",
    "source": "Eurostat",
    "attention": "",
    "comparaison": {
     "titre": "PIB par habitant en pouvoir d'achat (UE = 100)",
     "unite": "",
     "lignes": [
      [
       "Fin des années 1990",
       "116",
       "repere"
      ],
      [
       "2022",
       "98",
       "fait"
      ],
      [
       "2024",
       "99",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-01"
   },
   {
    "affirmation": "EUR-04",
    "valeur": "70 %",
    "texte": "de l'écart de richesse par habitant entre l'Europe et les États-Unis vient d'une productivité plus faible.",
    "source": "Rapport Draghi, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-04"
   },
   {
    "affirmation": "EUR-05",
    "valeur": "1,9 % du PIB",
    "texte": "pour la défense : 57 Md€ en 2025 (2,05 % selon la définition de l'OTAN).",
    "source": "OTAN, Eurostat, 2025",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-05"
   }
  ],
  "graphiques": [
   {
    "fichier": "pib_par_habitant_spa.png",
    "legende": "PIB par habitant en standards de pouvoir d'achat (UE à 27 = 100).",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-01"
   }
  ],
  "a_eviter": [
   {
    "id": "EUR-02",
    "dit": "On vient de passer derrière l’Italie en création de richesse par habitant",
    "verdict": "faux",
    "verite": "France et Italie étaient à égalité en 2022. La France est repassée devant d'un point en 2023 et en 2024.",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-02"
   },
   {
    "id": "EUR-03",
    "dit": "on était au 7e rang de création de richesse par habitant il y a 30 ans, qu'on est au 27e rang",
    "verdict": "trompeur",
    "verite": "La France est bien 27e en 2024, mais elle était 13e en 1995, pas 7e. Le recul est réel ; il le fait paraître deux fois plus fort.",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-03"
   },
   {
    "id": "EUR-06",
    "dit": "Le déficit commercial de l’Union européenne avec Pékin a atteint le niveau record de 360 milliards d’euros en 2025.",
    "verdict": "faux",
    "verite": "Le déficit est de 375 Md€ en 2025, mais ce n'est pas un record : celui de 2022 était de 398 Md€.",
    "lien": "https://verification-politique.vercel.app/lisnard/13-europe-international.html#EUR-06"
   }
  ]
 },
 {
  "id": "numerique",
  "nom": "Numérique, culture et société",
  "themes": [
   "T17",
   "T60",
   "T18",
   "T24",
   "T59"
  ],
  "chiffres": [
   {
    "affirmation": "NUM-02",
    "valeur": "285,9 Md$",
    "texte": "d'investissement privé dans l'IA aux États-Unis en 2025, contre 20,9 en Europe et 12,4 en Chine.",
    "source": "Stanford AI Index, 2026",
    "attention": "",
    "comparaison": {
     "titre": "Investissement privé dans l'IA, 2025",
     "unite": "Md$",
     "lignes": [
      [
       "États-Unis",
       "285,9",
       "fait"
      ],
      [
       "Europe",
       "20,9",
       "repere"
      ],
      [
       "Chine",
       "12,4",
       "repere"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/15-culture-numerique-ia.html#NUM-02"
   },
   {
    "affirmation": "NUM-01",
    "valeur": "Aucune",
    "texte": "entreprise européenne de plus de 100 Md€ n'a été créée à partir de rien en cinquante ans ; les six géants américains de plus de 1 000 Md€, si.",
    "source": "Rapport Draghi, 2024",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/15-culture-numerique-ia.html#NUM-01"
   },
   {
    "affirmation": "NUM-04",
    "valeur": "92 %",
    "texte": "de la capacité de production des semi-conducteurs les plus avancés était à Taïwan en 2019.",
    "source": "BCG-SIA",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/15-culture-numerique-ia.html#NUM-04"
   },
   {
    "affirmation": "REP-CULT-01",
    "valeur": "0,6 % du PIB",
    "texte": "de dépense publique pour la culture en 2024, plus que la moyenne de l'UE (0,5 %) et que l'Allemagne (0,4 %).",
    "source": "Eurostat, 2024",
    "attention": "",
    "lien": "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table",
    "question": "« Il va couper dans la culture »"
   }
  ],
  "graphiques": [],
  "a_eviter": [
   {
    "id": "CULT-01",
    "dit": "« Le ministère de la Culture dépense en moyenne 801 euros par habitant parisien contre 24 euros par habitant de la province… »",
    "verdict": "trompeur",
    "verite": "La statistique publique donne 196 € par habitant en Île-de-France contre 21 € ailleurs : un écart de 9 à 1, pas de 33 à 1, dû surtout aux grands établissements nationaux.",
    "lien": "https://verification-politique.vercel.app/lisnard/15-culture-numerique-ia.html#CULT-01"
   }
  ]
 },
 {
  "id": "cannes",
  "nom": "Cannes, bilan et stature",
  "themes": [
   "T37",
   "T38",
   "T39",
   "T58",
   "T40",
   "T41"
  ],
  "chiffres": [
   {
    "affirmation": "CAN-01",
    "valeur": "−81,3 M€",
    "texte": "de dette pour la ville de Cannes entre fin 2013 et fin 2025.",
    "source": "Comptes publics (DGFiP)",
    "attention": "La dette avait plus que doublé de 2001 à 2008, quand il était premier adjoint.",
    "comparaison": {
     "titre": "Baisse de la dette de la ville depuis fin 2013",
     "unite": "M€",
     "lignes": [
      [
       "À fin 2024",
       "76,1",
       "fait"
      ],
      [
       "À fin 2025",
       "81,3",
       "fait"
      ]
     ]
    },
    "lien": "https://verification-politique.vercel.app/lisnard/16-cannes-bilan.html#CAN-01"
   },
   {
    "affirmation": "CAN-03",
    "valeur": "−3,6 %",
    "texte": "sur les taux communaux d'impôts locaux en 2025, après onze ans sans hausse (2014-2024).",
    "source": "Comptes publics (DGFiP)",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/16-cannes-bilan.html#CAN-03"
   },
   {
    "affirmation": "CAN-02",
    "valeur": "× 2,8",
    "texte": "pour l'épargne nette de la ville (moyennes 2011-2013 contre 2023-2025).",
    "source": "Comptes publics (DGFiP)",
    "attention": "« Multipliée par dix » ne vaut qu'en partant de 2014, l'année la plus basse.",
    "lien": "https://verification-politique.vercel.app/lisnard/16-cannes-bilan.html#CAN-02"
   },
   {
    "affirmation": "CAN-05",
    "valeur": "21,0 %",
    "texte": "de pauvreté à Cannes, contre 14,9 % en France métropolitaine.",
    "source": "Insee, 2021",
    "attention": "",
    "lien": "https://verification-politique.vercel.app/lisnard/16-cannes-bilan.html#CAN-05"
   }
  ],
  "graphiques": [
   {
    "fichier": "dette_cannes.png",
    "legende": "Dette de la ville de Cannes.",
    "lien": "https://verification-politique.vercel.app/lisnard/16-cannes-bilan.html#CAN-01"
   }
  ],
  "a_eviter": []
 },
 {
  "id": "politique",
  "nom": "Positionnement politique",
  "themes": [
   "T31",
   "T32",
   "T33",
   "T34",
   "T35",
   "T36",
   "T47",
   "T43"
  ],
  "chiffres": [],
  "graphiques": [],
  "a_eviter": []
 },
 {
  "id": "campagne",
  "nom": "Campagne, style et médias",
  "themes": [
   "T42",
   "T44",
   "T45",
   "T46",
   "T55",
   "T26",
   "T27",
   "T28",
   "T29",
   "T30"
  ],
  "chiffres": [],
  "graphiques": [],
  "a_eviter": []
 }
];
