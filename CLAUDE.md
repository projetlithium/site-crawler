# CLAUDE.md — Guide du dépôt pour Claude Code

Ce dépôt est une **suite de compétences (skills) + orchestrateur** de prospection
municipale pour une agence d'image de marque au Québec. Il ne contient pas
d'application à compiler : le « produit » est l'ensemble des `SKILL.md` que Claude
Code charge automatiquement, plus deux scripts Python utilitaires.

## Point d'entrée
- Orchestrateur : `.claude/skills/prospection-municipale/SKILL.md`. Il définit la
  persona, les **règles dures**, le pipeline **mono-cible** en 8 étapes (une seule
  municipalité par exécution), la formule de qualification et le format de
  livraison. **Commence toujours par le lire** avant d'exécuter une prospection.

## Règles dures à ne jamais enfreindre
1. **Ne jamais envoyer** (ni créer un brouillon envoyable, ni planifier l'envoi)
   d'aucune communication sans approbation humaine explicite.
2. **Sauvegarder** la fiche de la municipalité cible en base
   (`base-donnees-prospects`) **avant** la livraison finale (et avant de traiter,
   le cas échéant, une autre cible).
3. **Aucune généralisation** : chaque affirmation est sourcée (URL + date) ou
   marquée `À VÉRIFIER`. Ne jamais inventer un courriel de contact.
4. **Ton institutionnel** (élus/fonctionnaires municipaux québécois, vouvoiement).

## Conventions
- **Langue** : tout le contenu destiné aux municipalités et aux skills est en
  **français** (québécois soigné).
- **Scripts** : Python 3, **bibliothèque standard uniquement**, aucune dépendance,
  aucun envoi réseau depuis `prospect_db.py`. `site_audit.py` fait une requête
  HTTP en lecture seule.
- **Base de données** : `data/prospects.json` (liste JSON, upsert par nom de
  municipalité). Ne pas éditer à la main pendant qu'un `add` tourne ; passer par
  le script.
- **Sources** : chaque fiche cite ses sources. Le fichier
  `recherche-municipalites/references/mrc-monteregie.md` est un point de départ
  **à reconfirmer**, jamais une source primaire.

## Où trouver quoi
| Besoin | Fichier |
|---|---|
| Règles + pipeline + scoring | `prospection-municipale/SKILL.md` |
| Grille logo (7 critères) | `audit-logo-municipal/references/grille-criteres-logo.md` |
| Grille site (10 critères) | `audit-site-web-municipal/references/grille-criteres-site.md` |
| Gabarits de courriel A/B/C | `redaction-courriel-prospection/templates/` |
| Arguments de vente | `redaction-courriel-prospection/references/arguments-de-vente.md` |
| Schéma de fiche | `base-donnees-prospects/references/schema-prospect.md` |
| Démarche téléphonique | `recherche-contact-municipal/references/demarche-telephonique.md` |

## Commandes utiles
```bash
python .claude/skills/audit-site-web-municipal/scripts/site_audit.py <url>
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py list
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py validate fiche.json
```
