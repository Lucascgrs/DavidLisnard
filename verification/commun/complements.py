"""Compléments au corpus du RAG, collectés directement sur le web quand le bucket R2 n'a pas encore les derniers textes.

python -m verification <clé> complements [depuis AAAA-MM-JJ]

Deux sources par personne (COMPLEMENTS ci-dessous) :
- les flux RSS de ses sites et de ceux de son parti : chaque article, texte intégral du flux (content:encoded) ;
- les vidéos de sa chaîne YouTube publiées depuis la date donnée : sous-titres automatiques de YouTube en français
  (yt-dlp, sans télécharger la vidéo), découpés en passages d'environ une minute avec leur lien horodaté.

Les fichiers bruts sont gardés tels quels dans <corpus>/web/ (flux XML, sous-titres VTT) et décrits dans
<corpus>/inventaire_complements.json (adresse, date, empreinte SHA-256). Les textes sont écrits dans le corpus, au
même format que les Parquet du RAG :
  communication-parti__complements-<date>.parquet   (articles des flux)
  videos__complements-youtube-<date>.parquet        (passages des sous-titres)

Limites, à garder en tête à la lecture :
- les sous-titres automatiques ne disent pas qui parle : parle_personne est vide. Questions de la salle, animateurs et
  autres orateurs sont mêlés au texte ; c'est à la lecture qu'on ne retient que ce que dit la personne ;
- un article du site du parti engage le parti, pas forcément la personne : le support le précise (« site de LFI »).
"""
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, date
from email.utils import parsedate_to_datetime
from pathlib import Path

import pandas as pd
import requests

from .personnes import personne as fiche

COMPLEMENTS = {
    "melenchon": {
        "flux": [("https://lafranceinsoumise.fr/feed/", "site de la France insoumise"),
                 ("https://melenchon.fr/feed/", "blog de Jean-Luc Mélenchon")],
        "chaine": "https://www.youtube.com/@JLMelenchon/videos",
        "parti": "lfi",
    },
}
ENTETES = {"User-Agent": "Mozilla/5.0 (verification-factuelle; usage non commercial)"}
NS = {"content": "http://purl.org/rss/1.0/modules/content/", "dc": "http://purl.org/dc/elements/1.1/"}


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _texte_html(h: str) -> str:
    h = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>", "\n", h or "")
    t = re.sub(r"<[^>]+>", " ", h)
    t = re.sub(r"&nbsp;|&#160;", " ", t)
    import html
    t = html.unescape(t)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", t)).strip()


def _deja_dans_le_corpus(dossier: Path) -> set:
    vus = set()
    for f in dossier.glob("*.parquet"):
        if "__complements-" in f.name:
            continue
        d = pd.read_parquet(f, columns=[c for c in ["url_source", "publication_id"] if c in pd.read_parquet(f).columns])
        for c in d.columns:
            vus |= set(d[c].dropna().astype(str))
    return vus


def flux(p, conf, web: Path, inventaire: list, jour: str) -> pd.DataFrame:
    lignes = []
    for url, nom in conf["flux"]:
        r = requests.get(url, headers=ENTETES, timeout=60)
        r.raise_for_status()
        f = web / f"flux_{re.sub(r'[^a-z0-9]+', '_', url.split('//')[1].lower()).strip('_')}_{jour}.xml"
        f.write_bytes(r.content)
        inventaire.append({"fichier": f.relative_to(p.corpus).as_posix(), "url": url, "octets": len(r.content), "sha256": _sha(r.content),
                           "telecharge_le": datetime.now().isoformat(timespec="seconds")})
        for it in ET.fromstring(r.content).findall(".//item"):
            lien = it.findtext("link") or ""
            c = it.find("content:encoded", NS)
            texte = _texte_html(c.text if c is not None else it.findtext("description"))
            quand = parsedate_to_datetime(it.findtext("pubDate")).date().isoformat()
            lignes.append({"id": "complements:flux:" + hashlib.sha1(lien.encode()).hexdigest()[:16], "type_source": "communication-parti",
                           "parti": conf["parti"], "personne": p.nom, "sous_type": nom, "titre": (it.findtext("title") or "").strip(),
                           "date": quand, "url_source": lien, "texte": texte, "nb_caracteres": len(texte), "format_origine": "rss",
                           "fichier_origine": f.relative_to(p.corpus).as_posix(), "auteur": it.findtext("dc:creator", namespaces=NS) or ""})
    return pd.DataFrame(lignes)


def _vtt(chemin: Path) -> list[tuple[float, str]]:
    """Sous-titres automatiques YouTube : chaque bloc ajoute une ligne de mots horodatés (balises <c>) ; on garde ces
    lignes-là, une seule fois, avec leur heure de début."""
    out, debut = [], 0.0
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d+):(\d+):(\d+)\.(\d+) -->", ligne)
        if m:
            debut = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) + int(m[4]) / 1000
        elif "<c>" in ligne:
            out.append((debut, re.sub(r"<[^>]+>", "", ligne).strip()))
    return out


def videos(p, conf, web: Path, inventaire: list, depuis: str, deja: set) -> pd.DataFrame:
    yt = [sys.executable, "-m", "yt_dlp", "--no-update", "-q"]
    liste = subprocess.run(yt + ["--flat-playlist", "--playlist-end", "40", "--print", "%(id)s", conf["chaine"]],
                           capture_output=True, text=True, encoding="utf-8").stdout.split()
    lignes = []
    for vid in liste:
        if vid in deja:
            continue
        info = subprocess.run(yt + ["--skip-download", "--write-auto-subs", "--sub-langs", "fr", "--sub-format", "vtt",
                                    "--print", "%(upload_date)s|%(title)s|%(channel)s", "--no-simulate",
                                    "-o", str(web / f"{vid}.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"],
                              capture_output=True, text=True, encoding="utf-8").stdout.strip().splitlines()
        if not info:
            continue
        jour, titre, chaine = info[-1].split("|", 2)
        quand = f"{jour[:4]}-{jour[4:6]}-{jour[6:]}"
        f = web / f"{vid}.fr.vtt"
        if quand < depuis:
            f.unlink(missing_ok=True)
            continue
        if not f.exists():
            print(f"   pas de sous-titres français : {vid} {titre}")
            continue
        b = f.read_bytes()
        inventaire.append({"fichier": f.relative_to(p.corpus).as_posix(), "url": f"https://www.youtube.com/watch?v={vid}",
                           "titre": titre, "date": quand, "octets": len(b), "sha256": _sha(b),
                           "telecharge_le": datetime.now().isoformat(timespec="seconds")})
        mots = _vtt(f)
        k, bloc, t0 = 0, [], 0.0
        for i, (t, txt) in enumerate(mots + [(1e9, "")]):
            if bloc and (t - t0 >= 60 or i == len(mots)):
                texte = " ".join(bloc)
                lien = f"https://www.youtube.com/watch?v={vid}&t={int(t0)}s"
                lignes.append({"id": f"complements:youtube:{vid}:{k}", "type_source": "videos", "parti": conf["parti"], "personne": p.nom,
                               "sous_type": "youtube-sous-titres-auto", "titre": titre, "date": quand, "url_source": lien,
                               "texte": texte, "nb_caracteres": len(texte), "format_origine": "sous-titres automatiques YouTube",
                               "fichier_origine": f.relative_to(p.corpus).as_posix(), "compte": chaine, "publication_id": vid,
                               "publication_lien": f"https://www.youtube.com/watch?v={vid}", "passage": k, "debut_s": t0,
                               "lien_horodate": lien, "parle_personne": None})
                k, bloc = k + 1, []
            if txt:
                if not bloc:
                    t0 = t
                bloc.append(txt)
    return pd.DataFrame(lignes)


def collecter(cle: str | None = None, depuis: str | None = None) -> list[Path]:
    p = fiche(cle)
    if p.cle not in COMPLEMENTS:
        raise SystemExit(f"Pas de compléments définis pour {p.nom} (COMPLEMENTS dans verification/commun/complements.py)")
    conf = COMPLEMENTS[p.cle]
    web = p.corpus / "web"
    web.mkdir(parents=True, exist_ok=True)
    jour = date.today().isoformat()
    inv_p = p.corpus / "inventaire_complements.json"
    inventaire = json.loads(inv_p.read_text(encoding="utf-8")) if inv_p.exists() else []
    deja = _deja_dans_le_corpus(p.corpus)
    if depuis is None:
        dates = [pd.read_parquet(f, columns=["date"]).date.dropna().max() for f in p.corpus.glob("videos__*.parquet")
                 if "__complements-" not in f.name]
        depuis = max(d for d in dates if d)
    faits = []
    a = flux(p, conf, web, inventaire, jour)
    a = a[~a.url_source.isin(deja)]
    if len(a):
        sortie = p.corpus / f"communication-parti__complements-{jour}.parquet"
        a.to_parquet(sortie, index=False)
        faits.append(sortie)
    v = videos(p, conf, web, inventaire, depuis, deja)
    if len(v):
        sortie = p.corpus / f"videos__complements-youtube-{jour}.parquet"
        v.to_parquet(sortie, index=False)
        faits.append(sortie)
    inv_p.write_text(json.dumps(inventaire, ensure_ascii=False, indent=2), encoding="utf-8")
    return faits
