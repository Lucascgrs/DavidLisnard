// Onglet « Réponses » : toute la bibliothèque des réponses préparées, rangée par grand thème, sans passer par un
// commentaire. Pour chaque grand thème : quelques chiffres clés sourcés (affirmations vérifiées, ou repères : chiffres
// publics qui répondent aux questions des commentaires, avec la question affichée), les
// graphiques de la vérification, puis les réponses de chaque thème, objection par objection, avec leurs versions
// (styles) à choisir d'un clic, et ce qu'il ne faut pas reprendre.
// Les grands thèmes, chiffres et graphiques viennent de js/argumentaire.js, écrit par moderation/argumentaire.py ; les
// réponses viennent de la base (comme le panneau). Chiffres et graphiques se copient ou se téléchargent en image, à
// coller sous un commentaire Facebook.
import { DOSSIERS } from "./argumentaire.js";
import { STYLES, nomTheme, ouvrirEdition, reponsesDu, themesActifs } from "./reponses.js";
import { etat } from "./donnees.js";

const normal = (s) => (s || "").normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
const nombre = (n) => n.toLocaleString("fr-FR");
const choixStyle = new Map();   // objection → id de la réponse montrée
const ouverts = new Set();      // blocs « À ne pas reprendre » dépliés

function el(balise, attrs = {}, ...enfants) {
  const n = document.createElement(balise);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") n.className = v;
    else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else n.setAttribute(k, v === true ? "" : v);
  }
  for (const e of enfants.flat()) if (e != null && e !== false) n.append(e instanceof Node ? e : String(e));
  return n;
}

// ── Grands thèmes : ceux de argumentaire.js, plus « Autres sujets » pour les thèmes ajoutés par les modérateurs ──
function dossiers() {
  const ranges = new Set(DOSSIERS.flatMap((d) => d.themes));
  const actifs = new Set(themesActifs().map((t) => t.id));
  const liste = DOSSIERS.map((d) => ({ ...d, themes: d.themes.filter((t) => actifs.has(t)) }));
  const autres = themesActifs().map((t) => t.id).filter((t) => !ranges.has(t));
  if (autres.length) liste.push({ id: "autres", nom: "Autres sujets", themes: autres, chiffres: [], graphiques: [], a_eviter: [] });
  return liste;
}

/** Nombre de commentaires de chaque grand thème (liste de gauche seulement), parmi les groupes chargés. */
function compter(commentaires, themesDu) {
  const parDossier = new Map();
  const dossierDe = new Map(dossiers().flatMap((d) => d.themes.map((t) => [t, d.id])));
  for (const c of commentaires) {
    const ds = new Set(themesDu(c).filter((t) => dossierDe.has(t)).map((t) => dossierDe.get(t)));
    for (const d of ds) parDossier.set(d, (parDossier.get(d) || 0) + 1);
  }
  return parDossier;
}

// ── Copier, télécharger ─────────────────────────────────────────────────────────────────────────────────────
async function copierTexte(texte) {
  try {
    await navigator.clipboard.writeText(texte);
  } catch {
    const zone = el("textarea", { class: "sr" });
    zone.value = texte;
    document.body.append(zone);
    zone.select();
    document.execCommand("copy");
    zone.remove();
  }
}
/** image : la promesse du fichier PNG, passée telle quelle (Safari l'exige pour garder le geste de l'utilisateur). */
async function copierImage(image, outils) {
  try {
    await navigator.clipboard.write([new ClipboardItem({ "image/png": image })]);
    outils.message("Image copiée : collez-la dans la zone de commentaire (Ctrl+V).");
  } catch {
    outils.message("Ce navigateur ne copie pas les images : utilisez « Télécharger ».");
  }
}
function telecharger(blob, nom) {
  const url = URL.createObjectURL(blob);
  const a = el("a", { href: url, download: nom });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);
}
const fichierGraphe = (g) => fetch(`graphiques/${g.fichier}`).then((r) => r.blob());
const nomFichier = (s) => normal(s).replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 60) || "chiffre";

// ── Image d'un chiffre clé (1200 × 675, le format des images de Facebook) ───────────────────────────────────
const valeurNum = (v) => Number(String(v).replace(/[\s  ]/g, "").replace(",", "."));

function lignesDe(ctx, texte, largeur) {
  const mots = texte.split(/ +/), lignes = [];  // espaces ordinaires seulement : les insécables tiennent les nombres
  let ligne = "";
  for (const m of mots) {
    const essai = ligne ? `${ligne} ${m}` : m;
    if (ctx.measureText(essai).width > largeur && ligne) { lignes.push(ligne); ligne = m; } else ligne = essai;
  }
  if (ligne) lignes.push(ligne);
  return lignes;
}

function imageChiffre(dossier, c) {
  const W = 1200, H = 675, M = 64;
  const toile = el("canvas", { width: W, height: H });
  const ctx = toile.getContext("2d");
  const police = (taille, gras = false) => `${gras ? "700 " : ""}${taille}px system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`;
  ctx.fillStyle = "#ffffff"; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = "#1d4fb8"; ctx.fillRect(0, 0, W, 16);
  ctx.fillStyle = "#ffd23f"; ctx.fillRect(M, 16, 120, 8);
  ctx.textBaseline = "alphabetic";
  ctx.fillStyle = "#1a47a6"; ctx.font = police(24, true);
  ctx.fillText(dossier.nom.toUpperCase(), M, 76);

  const barres = c.comparaison?.lignes || [];
  const largeurTexte = barres.length ? 520 : W - 2 * M;
  let taille = 112;
  ctx.font = police(taille, true);
  while (ctx.measureText(c.valeur).width > largeurTexte && taille > 48) ctx.font = police(taille -= 4, true);
  ctx.fillStyle = "#1d4fb8";
  ctx.fillText(c.valeur, M, 100 + taille);

  ctx.font = police(34);
  ctx.fillStyle = "#16203a";
  let y = 100 + taille + 58;
  for (const l of lignesDe(ctx, c.texte, largeurTexte).slice(0, 7)) { ctx.fillText(l, M, y); y += 46; }

  if (barres.length) {
    const x0 = 640, x1 = W - M, max = Math.max(...barres.map((b) => valeurNum(b[1])));
    const pas = Math.min(96, 420 / barres.length);
    let yb = 130;
    ctx.font = police(22, true); ctx.fillStyle = "#4c5670";
    const titre = c.comparaison.titre + (c.comparaison.unite ? ` (${c.comparaison.unite})` : "");
    for (const l of lignesDe(ctx, titre, x1 - x0).slice(0, 2)) { ctx.fillText(l, x0, yb); yb += 30; }
    yb += 14;
    for (const [libelle, valeur, role] of barres) {
      ctx.font = police(22); ctx.fillStyle = "#16203a";
      ctx.fillText(libelle, x0, yb);
      const long = Math.max(6, (valeurNum(valeur) / max) * (x1 - x0 - 120));
      ctx.fillStyle = role === "fait" ? "#1d4fb8" : "#a3a8b3";
      ctx.beginPath(); ctx.roundRect(x0, yb + 10, long, 30, 6); ctx.fill();
      ctx.font = police(24, true); ctx.fillStyle = role === "fait" ? "#1a47a6" : "#4c5670";
      ctx.fillText(valeur, x0 + long + 12, yb + 34);
      yb += pas;
    }
  }

  ctx.fillStyle = "#dde3ee"; ctx.fillRect(M, H - 86, W - 2 * M, 2);
  ctx.font = police(22); ctx.fillStyle = "#4c5670";
  ctx.fillText(`Source : ${c.source}`, M, H - 44);
  return new Promise((ok) => toile.toBlob(ok, "image/png"));
}

// ── Morceaux de page ────────────────────────────────────────────────────────────────────────────────────────
function ligneChiffre(d, c, outils) {
  return el("tr", {},
    el("td", { class: "valeur-cle" }, c.valeur),
    el("td", {}, c.question && el("span", { class: "question-cle" }, "Pour répondre à : ", c.question),
      el("span", { class: "texte-cle" }, c.texte),
      c.attention && el("span", { class: "attention" }, "⚠ ", c.attention)),
    el("td", { class: "source-cle" }, el("a", { href: c.lien, target: "_blank", rel: "noopener noreferrer",
      title: c.question ? "Voir les données à la source" : "Voir la vérification détaillée" }, c.source, " ↗")),
    el("td", { class: "actions-cle" },
      el("button", { type: "button", class: "bouton", onclick: async () => {
        await copierTexte(`${c.valeur} ${c.texte} (Source : ${c.source})`);
        outils.message("Chiffre copié, avec sa source.");
      } }, "Copier"),
      el("button", { type: "button", class: "bouton", title: "Image à joindre sous un commentaire", onclick: async () => {
        telecharger(await imageChiffre(d, c), `${nomFichier(c.valeur + " " + c.texte)}.png`);
      } }, "⤓ Image"),
      el("button", { type: "button", class: "lien", onclick: () => copierImage(imageChiffre(d, c), outils) }, "copier l'image")));
}

/** lignes : [[grand thème, chiffre]…] (le grand thème sert au titre de l'image). */
function tableauChiffres(lignes, outils, titre = "Chiffres clés") {
  if (!lignes.length) return null;
  return el("section", { class: "bloc-arg carte" },
    el("h3", {}, titre),
    el("p", { class: "pale sous-titre" }, "Vérifiés sur les données publiques. Copiez la phrase, ou l'image à coller ou joindre sous un commentaire."),
    el("div", { class: "tableau-cadre" }, el("table", { class: "tableau tableau-chiffres" },
      el("tbody", {}, lignes.map(([d, c]) => ligneChiffre(d, c, outils))))));
}

function grapheCarte(g, outils) {
  return el("figure", { class: "graphe-arg carte" },
    el("a", { href: `graphiques/${g.fichier}`, target: "_blank", rel: "noopener", title: "Ouvrir en grand" },
      el("img", { src: `graphiques/${g.fichier}`, alt: g.legende, loading: "lazy", decoding: "async" })),
    el("figcaption", {}, g.legende, g.question && el("span", { class: "question-cle" }, "Pour répondre à : ", g.question)),
    el("div", { class: "actions" },
      el("button", { type: "button", class: "bouton principal", onclick: async () => telecharger(await fichierGraphe(g), g.fichier) }, "⤓ Télécharger"),
      el("button", { type: "button", class: "bouton", onclick: () => copierImage(fichierGraphe(g), outils) }, "Copier l'image"),
      el("a", { class: "lien", href: g.lien, target: "_blank", rel: "noopener noreferrer" }, "Vérification ↗")));
}

/** Les réponses d'un thème, par objection ; chaque objection montre une version à la fois, au choix du style. */
function objections(liste) {
  const groupes = new Map();
  for (const r of [...liste].sort((a, b) => (a.ordre ?? 0) - (b.ordre ?? 0) || a.titre.localeCompare(b.titre))) {
    const cle = `${r.theme}\u0000${r.objection}`;
    if (!groupes.has(cle)) groupes.set(cle, { cle, theme: r.theme, objection: r.objection, liste: [] });
    groupes.get(cle).liste.push(r);
  }
  return [...groupes.values()];
}

function carteObjection(g, outils, avecTheme = false) {
  const zone = el("article", { class: "objection-arg carte" });
  const poser = () => {
    const choisie = g.liste.find((r) => r.id === choixStyle.get(g.cle)) || g.liste[0];
    zone.replaceChildren(...[
      el("h4", {}, g.objection, avecTheme && el("small", { class: "pale" }, ` · ${nomTheme(g.theme)}`)),
      el("div", { class: "segments versions", role: "tablist", "aria-label": "Versions de la réponse" },
        g.liste.map((r) => el("button", {
          type: "button", role: "tab", class: `s-style-${r.style}`, "aria-selected": String(r === choisie), title: r.titre,
          onclick: () => { choixStyle.set(g.cle, r.id); poser(); },
        }, STYLES[r.style] || r.style))),
      el("p", { class: "titre-version" }, choisie.titre),
      el("p", { class: "texte-reponse" }, choisie.texte),
      choisie.gif && el("p", { class: "gif pale" }, "GIF suggéré : chercher « ", el("strong", {}, choisie.gif), " » dans les GIF de Facebook."),
      choisie.sources && el("p", { class: "sources pale" }, `Sources : ${choisie.sources}`),
      el("div", { class: "actions" },
        el("button", { type: "button", class: "bouton principal", onclick: async () => {
          await copierTexte(choisie.texte);
          outils.message("Réponse copiée : collez-la sous le commentaire.");
        } }, "Copier"),
        el("span", { class: "espace" }),
        el("button", { type: "button", class: "lien", onclick: () => ouvrirEdition(choisie, outils) }, "Modifier")),
    ].filter(Boolean));  // replaceChildren écrirait « null » pour une ligne absente (pas de GIF)
  };
  poser();
  return zone;
}

function blocTheme(t, outils) {
  const liste = reponsesDu(t);
  return el("section", { class: "theme-arg", id: `theme-${t}` },
    el("div", { class: "tete-theme" },
      el("h3", {}, nomTheme(t)),
      el("span", { class: "espace" }),
      el("button", { type: "button", class: "bouton", onclick: () => ouvrirEdition({ theme: t }, outils) }, "+ Ajouter une réponse")),
    etat.themesRep.get(t)?.definition && el("p", { class: "pale definition" }, etat.themesRep.get(t).definition),
    liste.length ? el("div", { class: "objections" }, objections(liste).map((g) => carteObjection(g, outils)))
      : el("p", { class: "vide-reponses" }, "Pas encore de réponse pour ce thème."));
}

function aEviter(d) {
  if (!d.a_eviter.length) return null;
  const det = el("details", { class: "bloc-arg carte a-eviter", open: ouverts.has(d.id) },
    el("summary", {}, el("strong", {}, `À ne pas reprendre (${d.a_eviter.length})`),
      el("span", { class: "pale" }, " · des chiffres de David Lisnard que les données publiques contredisent ou nuancent fortement")),
    el("ul", {}, d.a_eviter.map((a) => el("li", {},
      el("p", { class: "dit" }, "« ", a.dit, " »"),
      a.verite && el("p", {}, el("strong", {}, "En réalité : "), a.verite, " ",
        el("a", { href: a.lien, target: "_blank", rel: "noopener noreferrer" }, "détail ↗"))))));
  det.addEventListener("toggle", () => { if (det.open) ouverts.add(d.id); else ouverts.delete(d.id); });
  return det;
}

function contenuDossier(d, outils) {
  return [
    el("header", { class: "tete-dossier carte" },
      el("h2", {}, d.nom),
      el("nav", { class: "sommaire-themes", "aria-label": "Thèmes" },
        d.themes.map((t) => el("a", { href: `#theme-${t}`, class: "puce-theme", onclick: (e) => {
          e.preventDefault(); document.getElementById(`theme-${t}`)?.scrollIntoView({ behavior: "smooth", block: "start" });
        } }, nomTheme(t))))),
    tableauChiffres(d.chiffres.map((c) => [d, c]), outils),
    d.graphiques.length > 0 && el("section", { class: "bloc-arg" },
      el("h3", {}, "Graphiques"),
      el("div", { class: "grille-graphes" }, d.graphiques.map((g) => grapheCarte(g, outils)))),
    !d.chiffres.length && !d.graphiques.length && d.id !== "autres"
      && el("p", { class: "pale" }, "Pas de chiffre vérifié pour ce sujet : les réponses portent sur la stratégie, le style ou le positionnement."),
    aEviter(d),
    el("section", { class: "bloc-arg" },
      el("h3", { class: "titre-reponses" }, "Réponses préparées"),
      d.themes.map((t) => blocTheme(t, outils))),
  ];
}

function contenuRecherche(texte, liste, outils) {
  const mots = normal(texte).split(/\s+/).filter(Boolean);
  const ok = (s) => mots.every((m) => normal(s).includes(m));
  const reps = [...etat.reponses.values()].filter((r) => r.actif && ok(`${r.titre} ${r.texte} ${r.objection} ${nomTheme(r.theme)}`));
  const chiffres = liste.flatMap((d) => d.chiffres.filter((c) => ok(`${c.valeur} ${c.texte} ${c.source} ${d.nom}`)).map((c) => [d, c]));
  const graphes = liste.flatMap((d) => d.graphiques.filter((g) => ok(`${g.legende} ${d.nom}`)));
  if (!reps.length && !chiffres.length && !graphes.length) return [el("div", { class: "vide carte" }, "Rien ne contient ces mots.")];
  return [
    tableauChiffres(chiffres, outils, `Chiffres clés (${chiffres.length})`),
    graphes.length > 0 && el("section", { class: "bloc-arg" }, el("h3", {}, `Graphiques (${graphes.length})`),
      el("div", { class: "grille-graphes" }, graphes.map((g) => grapheCarte(g, outils)))),
    reps.length > 0 && el("section", { class: "bloc-arg" }, el("h3", { class: "titre-reponses" }, `Réponses (${reps.length})`),
      el("div", { class: "objections" }, objections(reps).map((g) => carteObjection(g, outils, true)))),
  ];
}

// ── La vue ──────────────────────────────────────────────────────────────────────────────────────────────────
/** reglages : { dossier, texte } (gardés dans l'adresse) ; regler(cle, valeur) les enregistre sans tout redessiner. */
export function vueReponses(zone, { commentaires, themesDu, reglages, regler, outils }) {
  const liste = dossiers();
  if (!etat.reponses.size) {
    zone.replaceChildren(el("div", { class: "vide carte" }, etat.complet ? "Aucune réponse préparée pour l'instant." : "Chargement…"));
    return;
  }
  const compte = compter(commentaires, themesDu);
  let choisi = liste.find((d) => d.id === reglages.dossier) || liste[0];
  let texte = reglages.texte || "";

  const contenu = el("div", { class: "contenu-arg" });
  const dessinerContenu = () => {
    contenu.replaceChildren(...(texte.trim() ? contenuRecherche(texte, liste, outils)
      : contenuDossier(choisi, outils)).filter(Boolean));
    for (const b of sommaire.querySelectorAll("button")) b.setAttribute("aria-current", String(!texte.trim() && b.dataset.id === choisi.id));
  };

  const recherche = el("input", { type: "search", placeholder: "Chercher une réponse, un chiffre…", value: texte, "aria-label": "Chercher" });
  let minuteur;
  recherche.addEventListener("input", () => {
    clearTimeout(minuteur);
    minuteur = setTimeout(() => { texte = recherche.value; regler("texte", texte); dessinerContenu(); }, 200);
  });
  const sommaire = el("nav", { class: "liste-dossiers", "aria-label": "Grands thèmes" },
    liste.map((d) => {
      const x = compte.get(d.id);
      const nRep = d.themes.reduce((s, t) => s + reponsesDu(t).length, 0);
      return el("button", { type: "button", "data-id": d.id, onclick: () => {
        choisi = d; texte = ""; recherche.value = "";
        regler("dossier", d.id); regler("texte", "");
        dessinerContenu();
        zone.scrollIntoView({ block: "start" });
      } },
      el("span", { class: "nom-dossier" }, d.nom),
      el("span", { class: "n" }, `${nRep} rép.${x ? ` · ${nombre(x)} com.` : ""}`));
    }));

  zone.replaceChildren(el("div", { class: "explorateur" },
    el("aside", { class: "filtres carte", "aria-label": "Grands thèmes" },
      el("fieldset", {}, el("legend", {}, "Rechercher"), recherche),
      el("fieldset", {}, el("legend", {}, "Grands thèmes"), sommaire),
      el("p", { class: "pale petit" }, "« com. » : commentaires du grand thème, parmi les groupes choisis à la connexion ; seuls ceux de « Cap 2027 avec David Lisnard » sont rangés par thème.")),
    contenu));
  dessinerContenu();
}
