// Lecture des données dans Supabase (lecture seule), avec la session ouverte par le mot de passe du site
// (connexion.js). Les filtres sont appliqués par la base : fonctions selection(f) et evolution(f) de commentaires/schema.sql.
import { SUPABASE_URL, SUPABASE_CLE } from "./config.js";
import { jetonAcces, sessionRefusee, NonConnecte } from "./connexion.js";

const REST = `${SUPABASE_URL}/rest/v1`;
// Modèle normalisé (commentaires/schema.sql) : source, compte et groupe se lisent par la publication. remettre() redonne à
// chaque commentaire la forme qu'attendent les pages (cle « source:code », source, compte, groupe, parent).
const CHAMPS = "source:sources(nom),code,date,semaine,reponse,parent,likes,mots,texte,tonalite,forme,systeme,idees,"
  + "pertinence,cible,fiabilite,publications(titre,lien,code,date,comptes(nom,groupe))";

function remettre(c) {
  const source = c.source?.nom;
  const pub = c.publications || {};
  return {
    ...c, source, cle: `${source}:${c.code}`, compte: pub.comptes?.nom, groupe: pub.comptes?.groupe,
    parent: c.parent ? `${source}:${c.parent}` : null,
    publications: { titre: pub.titre, lien: pub.lien, code: pub.code, date: pub.date },
  };
}

async function demander(chemin, { methode = "GET", corps, entetes = {}, signal } = {}) {
  let jet;
  try { jet = await jetonAcces(); } catch (e) { if (e instanceof NonConnecte) sessionRefusee(); throw e; }
  const r = await fetch(`${REST}/${chemin}`, {
    method: methode, signal,
    headers: { apikey: SUPABASE_CLE, Authorization: `Bearer ${jet}`, ...(corps ? { "Content-Type": "application/json" } : {}), ...entetes },
    body: corps ? JSON.stringify(corps) : undefined,
  });
  if (r.status === 401 || r.status === 403) { sessionRefusee(); throw new NonConnecte(); }
  if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
  return r;
}

const memoire = new Map();

/** « themes » est découpé à la publication (export.decouper_themes) : un en-tête et des morceaux, réassemblés ici. */
async function lireThemes() {
  const lignes = await (await demander("syntheses?nom=like.themes*&select=nom,donnees")).json();
  const tete = lignes.find((l) => l.nom === "themes")?.donnees;
  if (!tete) return undefined;
  const morceaux = lignes.filter((l) => l.nom.startsWith("themes.")).sort((a, b) => a.donnees.ordre - b.donnees.ordre);
  return { ...tete, themes: morceaux.flatMap((m) => m.donnees.themes) };
}

/** « meta », « cube » ou « themes », calculés à la publication (commentaires/export.py). Gardés le temps de la visite. */
export function synthese(nom) {
  if (!memoire.has(nom)) {
    memoire.set(nom, (async () => {
      const cle = `synthese:${nom}`;
      try {
        const garde = JSON.parse(sessionStorage.getItem(cle) || "null");
        if (garde && Date.now() - garde.t < 10 * 60 * 1000) return garde.d;
      } catch { /* stockage indisponible : on relit */ }
      const d = nom === "themes"
        ? await lireThemes()
        : (await (await demander(`syntheses?nom=eq.${nom}&select=donnees`)).json())[0]?.donnees;
      if (!d) throw new Error(`synthèse ${nom} absente`);
      try { sessionStorage.setItem(cle, JSON.stringify({ t: Date.now(), d })); } catch { /* trop gros ou interdit */ }
      return d;
    })().catch((e) => { memoire.delete(nom); throw e; }));
  }
  return memoire.get(nom);
}

/** Une page de commentaires de la sélection. tri : « date.desc », « pertinence.desc »… */
export async function selection(filtre, { tri = "date.desc.nullslast", limite = 30, decalage = 0, compter = false, signal } = {}) {
  const ordre = tri.includes("date") ? tri : `${tri},likes.desc,date.desc.nullslast`;
  // Le total se demande à part (fonction selection_total) : compté par PostgREST, il dépassait les 8 s permises.
  // Il est rendu comme une promesse : la liste s'affiche sans l'attendre, et son échec ne bloque pas la page.
  const total = compter
    ? demander("rpc/selection_total", { methode: "POST", corps: filtre, signal }).then((t) => t.json()).then(Number)
    : null;
  total?.catch(() => {});  // un échec est traité par la page ; on évite l'alerte « promesse non traitée »
  const r = await demander(`rpc/selection?select=${CHAMPS}&order=${ordre}&limit=${limite}&offset=${decalage}`, {
    methode: "POST", corps: filtre, signal,
  });
  const lignes = (await r.json()).map(remettre);
  return { lignes, total };
}

export async function evolution(filtre, signal) {
  const r = await demander("rpc/evolution", { methode: "POST", corps: filtre, signal });
  return r.json();
}

export async function commentaire(cle) {
  const r = await demander(`rpc/commentaire?select=${CHAMPS}`, { methode: "POST", corps: { cle } });
  const c = (await r.json())[0];
  return c ? remettre(c) : null;
}
