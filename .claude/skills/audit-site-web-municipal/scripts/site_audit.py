#!/usr/bin/env python3
"""site_audit.py — Extracteur de signaux de désuétude d'un site web municipal.

Récupère la page d'accueil d'un site et rapporte des signaux techniques factuels
qui appuient (sans les remplacer) les critères de la grille d'audit de site web.

Aucune dépendance externe : uniquement la bibliothèque standard Python 3.

Usage :
    python site_audit.py https://www.exemple.qc.ca
    python site_audit.py exemple.qc.ca --json

Les signaux sont des INDICES à interpréter, pas des verdicts.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import ssl
import sys
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (compatible; site-crawler-audit/1.0; prospection municipale)"
TIMEOUT = 20


def _setup_io() -> None:
    """Évite les plantages d'encodage sur les consoles Windows (cp1252)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def _normalize(url: str) -> str:
    if not re.match(r"^https?://", url, re.I):
        return "https://" + url
    return url


def fetch(url: str):
    """Retourne (url_finale, statut, en-têtes, corps_texte). Lève en cas d'échec."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:
        final_url = resp.geturl()
        raw = resp.read()
        charset = resp.headers.get_content_charset() or "utf-8"
        try:
            body = raw.decode(charset, errors="replace")
        except LookupError:
            body = raw.decode("utf-8", errors="replace")
        return final_url, resp.status, dict(resp.headers), body, len(raw)


def detect_cms(headers: dict, body: str) -> str | None:
    m = re.search(r'<meta[^>]+name=["\']generator["\'][^>]*content=["\']([^"\']+)',
                  body, re.I)
    if m:
        return m.group(1).strip()
    powered = headers.get("X-Powered-By")
    if powered:
        return f"X-Powered-By: {powered}"
    # Indices de plateformes / templates dans le balisage
    for needle, label in [
        (r"/wp-content/", "WordPress (indice)"),
        (r"Joomla", "Joomla (indice)"),
        (r"/templates/", "gabarit CMS (indice)"),
        (r"DotNetNuke|DNN", "DotNetNuke (indice)"),
        (r"FrontPage", "Microsoft FrontPage (indice)"),
        (r"Drupal", "Drupal (indice)"),
    ]:
        if re.search(needle, body, re.I):
            return label
    return None


def copyright_year(body: str) -> str | None:
    years = re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?(\d{4})",
                       body, re.I)
    if years:
        return max(years)  # l'année la plus récente affichée
    # repli : n'importe quelle année près du mot "droits réservés"
    m = re.search(r"(\d{4})[^<]{0,40}droits\s+réservés", body, re.I)
    return m.group(1) if m else None


def count_img_without_alt(body: str) -> tuple[int, int]:
    imgs = re.findall(r"<img\b[^>]*>", body, re.I)
    without = sum(1 for tag in imgs if not re.search(r"\balt\s*=", tag, re.I))
    return without, len(imgs)


def audit(url: str) -> dict:
    url = _normalize(url)
    result: dict = {
        "url_demandee": url,
        "consulte_le": _dt.date.today().isoformat(),
    }
    try:
        final_url, status, headers, body, nbytes = fetch(url)
    except (urllib.error.URLError, urllib.error.HTTPError, ssl.SSLError,
            TimeoutError, ConnectionError) as exc:
        # Tenter un repli HTTP si HTTPS échoue
        if url.startswith("https://"):
            try:
                final_url, status, headers, body, nbytes = fetch(
                    "http://" + url[len("https://"):])
                result["https"] = False
                result["note_https"] = f"HTTPS a échoué ({exc}); HTTP a répondu"
            except Exception as exc2:  # noqa: BLE001
                result["erreur"] = f"Inaccessible : {exc2}"
                return result
        else:
            result["erreur"] = f"Inaccessible : {exc}"
            return result
    else:
        result["https"] = final_url.startswith("https://")

    result["url_finale"] = final_url
    result["statut_http"] = status
    result["poids_html_ko"] = round(nbytes / 1024, 1)
    result["viewport"] = bool(re.search(
        r'<meta[^>]+name=["\']viewport["\']', body, re.I))
    result["layout_tableaux"] = len(re.findall(r"<table\b", body, re.I))
    result["cms"] = detect_cms(headers, body)
    result["copyright"] = copyright_year(body)
    without_alt, total_img = count_img_without_alt(body)
    result["images_sans_alt"] = without_alt
    result["images_total"] = total_img
    result["favicon"] = bool(re.search(
        r'<link[^>]+rel=["\'][^"\']*icon', body, re.I))
    result["open_graph"] = bool(re.search(
        r'<meta[^>]+property=["\']og:', body, re.I))
    result["media_queries"] = bool(re.search(r"@media\b", body, re.I))

    result["indices_desuetude"] = _flag(result)
    return result


def _flag(r: dict) -> list[str]:
    """Traduit les signaux bruts en indices lisibles (référencés aux critères)."""
    flags = []
    if r.get("https") is False:
        flags.append("Critère 3 : pas de HTTPS")
    if not r.get("viewport"):
        flags.append("Critère 1 : pas de balise viewport (probablement non responsive)")
    if r.get("layout_tableaux", 0) >= 3:
        flags.append(f"Critère 2 : {r['layout_tableaux']} balises <table> (mise en page en tableaux ?)")
    if r.get("cms"):
        flags.append(f"Critère 4 : plateforme détectée — {r['cms']}")
    cy = r.get("copyright")
    if cy and cy.isdigit() and int(cy) <= _dt.date.today().year - 2:
        flags.append(f"Critère 9 : copyright figé à {cy}")
    if r.get("images_total") and r["images_sans_alt"] / max(r["images_total"], 1) > 0.3:
        flags.append(f"Critère 6 : {r['images_sans_alt']}/{r['images_total']} images sans alt")
    if not r.get("favicon"):
        flags.append("Critère 10 : pas de favicon déclaré")
    if not r.get("open_graph"):
        flags.append("Critère 10 : pas de métadonnées Open Graph")
    return flags


def print_human(r: dict) -> None:
    print(f"\n=== Audit technique : {r['url_demandee']} ({r['consulte_le']}) ===")
    if r.get("erreur"):
        print(f"  [ERREUR] {r['erreur']}")
        print("  -> Réaliser l'audit manuellement (WebFetch) et le noter.")
        return
    def yn(v):
        return "oui" if v else "non"
    print(f"  URL finale        : {r.get('url_finale')}")
    print(f"  HTTPS             : {yn(r.get('https'))}")
    print(f"  Viewport (mobile) : {yn(r.get('viewport'))}")
    print(f"  Media queries     : {yn(r.get('media_queries'))}")
    print(f"  Mise en page table: {r.get('layout_tableaux')} balise(s) <table>")
    print(f"  CMS / plateforme  : {r.get('cms') or 'non détecté'}")
    print(f"  Copyright affiché : {r.get('copyright') or 'non trouvé'}")
    print(f"  Images sans alt   : {r.get('images_sans_alt')}/{r.get('images_total')}")
    print(f"  Favicon déclaré   : {yn(r.get('favicon'))}")
    print(f"  Open Graph        : {yn(r.get('open_graph'))}")
    print(f"  Poids HTML        : {r.get('poids_html_ko')} Ko")
    print("\n  Indices de désuétude (à confirmer visuellement) :")
    if r["indices_desuetude"]:
        for f in r["indices_desuetude"]:
            print(f"    • {f}")
    else:
        print("    (aucun signal automatique — juger visuellement)")
    print()


def main(argv=None) -> int:
    _setup_io()
    p = argparse.ArgumentParser(description="Signaux de désuétude d'un site web municipal.")
    p.add_argument("url", help="URL du site (avec ou sans https://)")
    p.add_argument("--json", action="store_true", help="Sortie JSON brute")
    args = p.parse_args(argv)
    result = audit(args.url)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_human(result)
    return 0 if not result.get("erreur") else 1


if __name__ == "__main__":
    sys.exit(main())
