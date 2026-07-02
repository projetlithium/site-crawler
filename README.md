# site-crawler — Prospection municipale (refonte d'image de marque)

Suite de **compétences Claude Code (skills)** + **orchestrateur** pour le
développement des affaires d'une agence de design spécialisée en **image de marque
institutionnelle** au Québec.

Objectif : évaluer **une** municipalité de la **Montérégie** (priorité aux MRC de
**Brome-Missisquoi** et **La Haute-Yamaska**) dont le **logo** et/ou le **site web**
est visuellement désuet, et produire une **fiche de diagnostic complète**
(désuétude logo + site, profil de problème, contact décisionnel, angle d'approche).
La suite **ne rédige ni n'envoie de courriel** : aucune communication n'est
transmise à la municipalité.

Le pipeline fonctionne en **mode mono-cible** : une seule municipalité par
exécution (pas de liste de 10, pas de classement).

## Comment l'utiliser

Dans Claude Code, ouvre ce dépôt et nomme la municipalité à évaluer :

> « Lance une prospection municipale pour la Ville de Cowansville. »

L'orchestrateur `prospection-municipale` se déclenche et enchaîne les étapes sur
cette seule cible. Si tu ne nommes personne (p. ex. « propose-moi une cible dans
Brome-Missisquoi »), il suggère quelques candidates et te demande laquelle traiter.
Tu peux aussi invoquer une sous-compétence seule (p. ex. « audite le logo de la
Ville de X »).

## Architecture

```
.claude/skills/
├── prospection-municipale/          ORCHESTRATEUR — persona, règles dures, pipeline mono-cible
├── recherche-municipalites/         Étape 1 — confirme la municipalité cible / propose une shortlist (+ réf. MRC)
├── audit-logo-municipal/            Étape 2 — grille de désuétude du logo (7 critères)
├── audit-site-web-municipal/        Étape 3 — grille de désuétude du site (10 critères) + site_audit.py
├── recherche-contact-municipal/     Étape 5 — DG / comms + courriel, ou démarche téléphonique
└── base-donnees-prospects/          Étape 6 — persistance data/prospects.json + prospect_db.py

data/                                Base de données des fiches (créée au 1er enregistrement)
```

### Le pipeline (une seule municipalité par exécution)

1. **Cibler** une municipalité — nommée par l'utilisateur, ou choisie dans une
   courte shortlist des MRC prioritaires.
2. **Auditer le logo** (7 critères : dégradés pré-2010, typo bitmap, iconographie
   cliché, palette non WCAG, incohérence des supports, pas de monochrome, pas de
   vectoriel).
3. **Auditer le site web** (10 critères : non responsive, HTTPS, CMS obsolète,
   WCAG, performance, cohérence avec le logo, contenu daté…).
4. **Qualifier** : `score = 2×critères_logo + 1×critères_site + 3 si incohérence`
   (indicateur de potentiel) ; seuil de prospect valable ≥ 2–3 critères documentés.
   Déterminer le **profil de problème dominant** (angle d'approche) :
   - **A** — incohérence visuelle → cohérence & gouvernance de marque
   - **B** — logo techniquement inutilisable → actif technique manquant
   - **C** — image perçue dépassée → positionnement, attractivité, fierté locale
5. **Trouver le contact** (directeur général / responsable des communications) ou
   préparer la démarche téléphonique.
6. **Enregistrer** la fiche en base **avant** la livraison finale.

## Règles non négociables (encodées dans l'orchestrateur)

1. **Aucune prise de contact sans approbation humaine.** La suite *diagnostique*
   et *documente* ; elle ne rédige ni n'envoie aucune communication.
2. **Sauvegarde avant de conclure** — la fiche est persistée avant la livraison
   finale (et avant toute autre cible).
3. **Zéro généralisation** — chaque constat est spécifique, sourcé (URL + date) ou
   marqué `À VÉRIFIER`.
4. **Ton institutionnel** adapté aux élus et fonctionnaires municipaux québécois.

## Outils (Python 3, sans dépendance)

```bash
# Signaux techniques de désuétude d'un site
python .claude/skills/audit-site-web-municipal/scripts/site_audit.py https://www.exemple.qc.ca

# Base de données des fiches prospect
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py list
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py add fiche.json
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py export-csv data/prospects.csv
```

## Conformité

Prospection B2G vers des coordonnées professionnelles publiques. La recherche de
contacts respecte la **Loi 25**. La suite ne transmet aucune communication : toute
prise de contact ultérieure, décidée par l'utilisateur hors de cet outil, devra
respecter la **LCAP** (identification de l'expéditeur, mécanisme de retrait).
