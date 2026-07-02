#!/usr/bin/env python3
"""prospect_db.py — Base de données des fiches prospect (prospection municipale).

Persiste, valide, met à jour et exporte les fiches prospect dans
`data/prospects.json` (à la racine du dépôt). Upsert par nom de municipalité.

Bibliothèque standard Python 3 uniquement — aucune dépendance, aucun envoi réseau.
Ce script STOCKE ; il n'envoie jamais de courriel et ne change jamais un statut
d'approbation tout seul.

Commandes :
    validate <fiche.json | ->      Valide une fiche sans l'enregistrer
    add <fiche.json | ->           Ajoute/met à jour une fiche (upsert)
    get "<municipalite>"           Affiche une fiche
    list                           Liste les fiches (résumé, tri par score desc.)
    export-csv <sortie.csv>        Exporte un tableau récapitulatif

Options : --db <chemin>  --json
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import json
import sys
from pathlib import Path

def _setup_io() -> None:
    """Évite les plantages d'encodage sur les consoles Windows (cp1252)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


REQUIRED = ["municipalite", "mrc", "score", "profil", "contact", "statut"]
PROFILS = {"A", "B", "C"}
STATUTS = {"À approuver", "Approuvé", "Envoyé", "Écarté"}
COURRIEL_STATUTS = {"confirmé", "déduit-à-vérifier", "générique", "à obtenir"}


def repo_root() -> Path:
    """Racine du dépôt = 5 niveaux au-dessus de ce script.

    .claude/skills/base-donnees-prospects/scripts/prospect_db.py → racine
    """
    return Path(__file__).resolve().parents[4]


def default_db() -> Path:
    return repo_root() / "data" / "prospects.json"


def load_db(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError(f"{path} devrait contenir une liste JSON de fiches.")
    return data


def save_db(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    tmp.replace(path)  # écriture atomique


def read_record(source: str) -> dict:
    """Lit une fiche JSON depuis un fichier ou '-' (stdin)."""
    if source == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(source).read_text(encoding="utf-8")
    rec = json.loads(raw)
    if not isinstance(rec, dict):
        raise ValueError("Une fiche doit être un objet JSON.")
    return rec


def validate(rec: dict) -> list[str]:
    """Retourne la liste des erreurs (vide si la fiche est valide)."""
    errors: list[str] = []
    for field in REQUIRED:
        if field not in rec or rec[field] in (None, "", []):
            errors.append(f"Champ obligatoire manquant ou vide : '{field}'")

    if "profil" in rec and rec["profil"] not in PROFILS:
        errors.append(f"'profil' doit être l'un de {sorted(PROFILS)} (reçu : {rec.get('profil')!r})")

    if "statut" in rec and rec["statut"] not in STATUTS:
        errors.append(f"'statut' doit être l'un de {sorted(STATUTS)} (reçu : {rec.get('statut')!r})")

    if "score" in rec and not isinstance(rec["score"], (int, float)):
        errors.append("'score' doit être numérique.")

    contact = rec.get("contact")
    if isinstance(contact, dict):
        if not contact.get("nom"):
            errors.append("contact.nom est requis (ou 'À obtenir').")
        cs = contact.get("statut_courriel")
        if cs is not None and cs not in COURRIEL_STATUTS:
            errors.append(f"contact.statut_courriel doit être l'un de {sorted(COURRIEL_STATUTS)}.")
    elif "contact" in rec:
        errors.append("'contact' doit être un objet.")

    return errors


def find_index(rows: list[dict], municipalite: str) -> int:
    key = municipalite.strip().casefold()
    for i, r in enumerate(rows):
        if str(r.get("municipalite", "")).strip().casefold() == key:
            return i
    return -1


def cmd_validate(args) -> int:
    rec = read_record(args.source)
    errors = validate(rec)
    if errors:
        print("[INVALIDE] Fiche non conforme :")
        for e in errors:
            print(f"   - {e}")
        return 1
    print(f"[OK] Fiche valide : {rec['municipalite']} ({rec.get('mrc', '?')})")
    return 0


def cmd_add(args) -> int:
    rec = read_record(args.source)
    errors = validate(rec)
    if errors:
        print("[REFUSE] Enregistrement refusé — fiche invalide :")
        for e in errors:
            print(f"   - {e}")
        return 1

    db_path = Path(args.db) if args.db else default_db()
    rows = load_db(db_path)
    today = _dt.date.today().isoformat()
    idx = find_index(rows, rec["municipalite"])

    if idx >= 0:
        rec.setdefault("date_creation", rows[idx].get("date_creation", today))
        rec["date_maj"] = today
        rows[idx] = rec
        action = "mise à jour"
    else:
        rec.setdefault("date_creation", today)
        rec["date_maj"] = today
        rows.append(rec)
        action = "enregistrée"

    save_db(db_path, rows)
    print(f"[OK] Fiche {action} : {rec['municipalite']} — statut « {rec['statut']} » "
          f"(score {rec['score']}, profil {rec['profil']}).")
    print(f"   Base : {db_path}  ({len(rows)} fiche(s))")
    return 0


def cmd_get(args) -> int:
    db_path = Path(args.db) if args.db else default_db()
    rows = load_db(db_path)
    idx = find_index(rows, args.municipalite)
    if idx < 0:
        print(f"Aucune fiche pour « {args.municipalite} ».")
        return 1
    if args.json:
        print(json.dumps(rows[idx], ensure_ascii=False, indent=2))
    else:
        r = rows[idx]
        c = r.get("contact", {})
        print(f"=== {r.get('municipalite')} ({r.get('mrc')}) ===")
        print(f"  Score {r.get('score')} · Profil {r.get('profil')} · Statut {r.get('statut')}")
        print(f"  Contact : {c.get('nom')} — {c.get('titre')} · {c.get('courriel')} "
              f"[{c.get('statut_courriel')}]")
        print(f"  Logo : critères {r.get('audit_logo', {}).get('criteres_coches')}")
        print(f"  Site : critères {r.get('audit_site', {}).get('criteres_coches')}")
        print(f"  Courriel : {r.get('courriel_propose', {}).get('statut', '—')}")
    return 0


def _score(r: dict):
    s = r.get("score")
    return s if isinstance(s, (int, float)) else -1


def cmd_list(args) -> int:
    db_path = Path(args.db) if args.db else default_db()
    rows = sorted(load_db(db_path), key=_score, reverse=True)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    if not rows:
        print(f"Base vide : {db_path}")
        return 0
    print(f"{len(rows)} fiche(s) — {db_path}\n")
    print(f"{'Score':>5}  {'Prof':4}  {'Statut':12}  {'MRC':20}  Municipalité")
    print("-" * 78)
    for r in rows:
        print(f"{str(r.get('score','?')):>5}  {str(r.get('profil','?')):4}  "
              f"{str(r.get('statut','?')):12}  {str(r.get('mrc','?'))[:20]:20}  "
              f"{r.get('municipalite','?')}")
    return 0


def cmd_export_csv(args) -> int:
    db_path = Path(args.db) if args.db else default_db()
    rows = sorted(load_db(db_path), key=_score, reverse=True)
    out = Path(args.sortie)
    out.parent.mkdir(parents=True, exist_ok=True)
    cols = ["municipalite", "mrc", "population", "score", "profil", "statut",
            "criteres_logo", "criteres_site", "contact_nom", "contact_titre",
            "contact_courriel", "statut_courriel", "site_officiel",
            "courriel_statut"]
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in rows:
            c = r.get("contact", {}) or {}
            pop = r.get("population", {})
            pop_val = pop.get("valeur") if isinstance(pop, dict) else pop
            w.writerow([
                r.get("municipalite", ""), r.get("mrc", ""), pop_val or "",
                r.get("score", ""), r.get("profil", ""), r.get("statut", ""),
                ";".join(map(str, (r.get("audit_logo", {}) or {}).get("criteres_coches", []))),
                ";".join(map(str, (r.get("audit_site", {}) or {}).get("criteres_coches", []))),
                c.get("nom", ""), c.get("titre", ""), c.get("courriel", ""),
                c.get("statut_courriel", ""), r.get("site_officiel", ""),
                (r.get("courriel_propose", {}) or {}).get("statut", ""),
            ])
    print(f"[OK] Export : {out}  ({len(rows)} ligne(s))")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Base de données des fiches prospect.")
    p.add_argument("--db", help="Chemin du fichier de base (défaut : data/prospects.json)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("validate", help="Valider une fiche sans l'enregistrer")
    sp.add_argument("source", help="Fichier JSON ou '-' pour stdin")
    sp.set_defaults(func=cmd_validate)

    sp = sub.add_parser("add", help="Ajouter/mettre à jour une fiche (upsert)")
    sp.add_argument("source", help="Fichier JSON ou '-' pour stdin")
    sp.set_defaults(func=cmd_add)

    sp = sub.add_parser("get", help="Afficher une fiche")
    sp.add_argument("municipalite")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_get)

    sp = sub.add_parser("list", help="Lister les fiches")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("export-csv", help="Exporter un récapitulatif CSV")
    sp.add_argument("sortie", help="Chemin du fichier CSV de sortie")
    sp.set_defaults(func=cmd_export_csv)

    return p


def main(argv=None) -> int:
    _setup_io()
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as exc:
        print(f"[ERREUR] Fichier introuvable : {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"[ERREUR] JSON invalide : {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"[ERREUR] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
