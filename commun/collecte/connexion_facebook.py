"""Sessions des comptes Facebook de collecte, utilisées par la source Facebook, qui les fait alterner.

    python -m commun.collecte.connexion_facebook                connexion de chaque compte de config/facebook.env
    python -m commun.collecte.connexion_facebook --compte 2     connexion du compte 2 seulement
    python -m commun.collecte.connexion_facebook --verifier     dit si les sessions enregistrées marchent encore

Comptes de config/facebook.env : FB_MAIL / FB_MDP (compte 1), FB_MAIL_2 / FB_MDP_2 (compte 2), etc., chacun avec un
nom facultatif (FB_NOM, FB_NOM_2) pour le journal. Fichiers du compte 1 : donnees/sessions/facebook_cookies.json,
facebook_gql_etat.json, facebook_profil/ ; du compte N (N ≥ 2) : facebookN_cookies.json, facebookN_gql_etat.json,
facebookN_profil/.

La connexion ouvre une seule fois Chrome, visible, avec un profil à part par compte : rien du compte personnel n'y
est chargé, et si Facebook demande une vérification (code reçu par mail, captcha), on peut y répondre dans cette
fenêtre (jusqu'à 10 minutes). La collecte, elle, n'ouvre aucun navigateur : elle envoie ses requêtes avec les cookies
enregistrés ici. Elle relance d'elle-même cette connexion si la session d'un compte a expiré.
"""
import argparse
import json
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from commun.config import FICHIER_FACEBOOK_ENV, SESSIONS, lire_env

FICHIER_COOKIES = SESSIONS / "facebook_cookies.json"  # compte 1
FICHIER_ETAT_GQL = SESSIONS / "facebook_gql_etat.json"  # cache de la bibliothèque (requêtes internes, jeton fb_dtsg)
PROFIL = SESSIONS / "facebook_profil"
COMPTES_MAX = 9
ATTENTE_MAX_S = 600
# En-têtes d'une vraie navigation : sans eux, Facebook répond « Error » (HTTP 400) aux pages demandées par un script.
NAVIGATEUR = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/151.0.0.0 Safari/537.36")
NAVIGATION = {
    "user-agent": NAVIGATEUR,
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "accept-language": "fr-FR,fr;q=0.9",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
}


class ErreurConnexion(Exception):
    """Erreur à montrer telle quelle."""


@dataclass
class Compte:
    numero: int
    mail: str = ""
    mdp: str = ""
    nom: str = ""

    def _fichier(self, suffixe: str) -> Path:
        return SESSIONS / ("facebook" + ("" if self.numero == 1 else str(self.numero)) + suffixe)

    @property
    def cookies(self) -> Path:
        return self._fichier("_cookies.json")

    @property
    def etat_gql(self) -> Path:
        return self._fichier("_gql_etat.json")

    @property
    def profil(self) -> Path:
        return self._fichier("_profil")

    @property
    def libelle(self) -> str:
        return f"compte {self.numero}" + (f" ({self.nom})" if self.nom else "")


def comptes() -> list[Compte]:
    """Les comptes de config/facebook.env qui ont un mail et un mot de passe, dans l'ordre."""
    env, sortie = lire_env(FICHIER_FACEBOOK_ENV), []
    for n in range(1, COMPTES_MAX + 1):
        suf = "" if n == 1 else f"_{n}"
        mail, mdp = env.get("FB_MAIL" + suf, ""), env.get("FB_MDP" + suf, "")
        if mail and mdp:
            sortie.append(Compte(n, mail, mdp, env.get("FB_NOM" + suf, "")))
    return sortie


def compte(numero: int = 1) -> Compte:
    """Le compte demandé (ses fichiers de session se trouvent même si config/facebook.env manque)."""
    return next((c for c in comptes() if c.numero == numero), Compte(numero))


def lire_cookies(c: Compte | None = None) -> list[dict]:
    try:
        return json.loads((c or compte()).cookies.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return []


def sauver_cookies(cookies: list[dict], c: Compte | None = None) -> None:
    SESSIONS.mkdir(exist_ok=True)
    fichier = (c or compte()).cookies
    tmp = fichier.with_suffix(".tmp")
    tmp.write_text(json.dumps(cookies, indent=1), encoding="utf-8")
    tmp.replace(fichier)


def oublier_jeton(c: Compte | None = None) -> None:
    """Le jeton fb_dtsg en cache est lié à l'ancienne session : gardé après une nouvelle connexion, Facebook refuse
    toutes les requêtes internes (pris à tort pour une demande de vérification, 2026-11-15)."""
    fichier = (c or compte()).etat_gql
    try:
        etat = json.loads(fichier.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return
    if etat.pop("fb_dtsg", None) is not None:
        fichier.write_text(json.dumps(etat), encoding="utf-8")


def verifier(c: Compte | None = None) -> str | None:
    """Nom du compte connecté si la session enregistrée marche, sinon None."""
    import requests
    cookies = lire_cookies(c)
    if not any(k.get("name") == "c_user" for k in cookies):
        return None
    s = requests.Session()
    s.headers.update(NAVIGATION)
    for k in cookies:
        s.cookies.set(k["name"], k["value"], domain=".facebook.com")
    try:
        r = s.get("https://www.facebook.com/", timeout=60)
    except requests.RequestException:
        return None
    m = re.search(r'"USER_ID":"(\d+)","NAME":"([^"]*)"', r.text)
    return m.group(2) if m and m.group(1) != "0" else None


def connecter(journal=print, c: Compte | None = None) -> None:
    """Ouvre Chrome, se connecte avec le compte de config/facebook.env, attend la session, enregistre les cookies."""
    from playwright.sync_api import sync_playwright
    c = c or compte()
    if not c.mail or not c.mdp:
        raise ErreurConnexion(f"config/facebook.env absent ou incomplet pour le {c.libelle} : copier "
                              "config/facebook.exemple.env en config/facebook.env et y mettre FB_MAIL et FB_MDP "
                              "(FB_MAIL_2 et FB_MDP_2 pour le compte 2…).")
    with sync_playwright() as p:
        try:
            ctx = p.chromium.launch_persistent_context(str(c.profil), channel="chrome", headless=False,
                                                       locale="fr-FR", viewport={"width": 1100, "height": 800})
        except Exception as e:
            raise ErreurConnexion(f"Chrome introuvable pour la connexion Facebook ({str(e).splitlines()[0][:120]}).")
        try:
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto("https://www.facebook.com/", wait_until="domcontentloaded", timeout=120000)
            page.wait_for_timeout(3000)
            if not any(k["name"] == "c_user" for k in ctx.cookies()):
                for libelle in ("Autoriser tous les cookies", "Allow all cookies",
                                "Refuser les cookies optionnels", "Decline optional cookies"):
                    try:
                        page.get_by_role("button", name=libelle).first.click(timeout=2000)
                        break
                    except Exception:
                        pass
                # Profil déjà connu de ce navigateur (2026-11-22) : Facebook montre « Continuer » au lieu du formulaire,
                # puis demande parfois le mot de passe seul.
                if not page.locator("input[name=email]").count():
                    try:
                        page.get_by_role("button", name="Continuer").first.click(timeout=5000)
                    except Exception:
                        page.get_by_role("button", name="Continue").first.click(timeout=5000)
                    page.wait_for_timeout(4000)
                if page.locator("input[name=email]").count():
                    page.fill("input[name=email]", c.mail)
                    page.wait_for_timeout(800)
                if page.locator("input[name=pass]").count():
                    page.fill("input[name=pass]", c.mdp)
                    page.wait_for_timeout(600)
                    page.keyboard.press("Enter")
                journal(f"   {c.libelle} : connexion envoyée ; si Facebook demande une vérification, y répondre dans "
                        f"la fenêtre Chrome (attente jusqu'à {ATTENTE_MAX_S // 60} min)")
            debut = time.time()
            while not any(k["name"] == "c_user" for k in ctx.cookies()):
                if time.time() - debut > ATTENTE_MAX_S:
                    raise ErreurConnexion(f"{c.libelle} : pas de session Facebook après {ATTENTE_MAX_S // 60} min "
                                          f"(page : {page.url}). Vérification non faite, ou identifiants refusés.")
                page.wait_for_timeout(2000)
            page.wait_for_timeout(5000)  # laisse Facebook poser xs, fr, etc.
            sauver_cookies([{"name": k["name"], "value": k["value"]} for k in ctx.cookies()
                            if "facebook.com" in k["domain"]], c)
            oublier_jeton(c)
        finally:
            ctx.close()


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="python -m commun.collecte.connexion_facebook", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--verifier", action="store_true", help="dit seulement si les sessions enregistrées marchent")
    ap.add_argument("--compte", type=int, help="numéro du compte (1, 2…) ; sans lui, tous les comptes")
    args = ap.parse_args()
    choisis = [compte(args.compte)] if args.compte else comptes()
    if not choisis:
        print("Aucun compte dans config/facebook.env (FB_MAIL et FB_MDP, FB_MAIL_2 et FB_MDP_2…).")
        sys.exit(1)
    tous_bons = True
    for c in choisis:
        if not args.verifier:
            print(f"Connexion du {c.libelle}…")
            try:
                connecter(c=c)
            except ErreurConnexion as e:
                print(f"Échec : {e}")
        nom = verifier(c)
        tous_bons = tous_bons and bool(nom)
        print(f"{c.libelle} : session valable, connecté en tant que « {nom} »." if nom else
              f"{c.libelle} : pas de session valable : lancer "
              f"« python -m commun.collecte.connexion_facebook --compte {c.numero} ».")
    sys.exit(0 if tous_bons else 1)


if __name__ == "__main__":
    main()
