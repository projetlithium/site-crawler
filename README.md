# site-crawler — Prospection municipale (refonte d'image de marque)

Suite de **compétences Claude Code (skills)** + **orchestrateur** pour le
développement des affaires d'une agence de design spécialisée en **image de marque
institutionnelle** au Québec.

Objectif : identifier des municipalités de la **Montérégie** (priorité aux MRC de
**Brome-Missisquoi** et **La Haute-Yamaska**) dont le **logo** et/ou le **site web**
sont visuellement désuets, puis préparer pour chacune une fiche prospect complète
et un courriel de prospection **à soumettre pour approbation** — jamais envoyé
automatiquement.

## Comment l'utiliser

Dans Claude Code, ouvre ce dépôt et lance simplement :

> « Lance une prospection municipale pour la MRC de Brome-Missisquoi. »

L'orchestrateur `prospection-municipale` se déclenche et enchaîne les étapes en
appelant les sous-compétences. Tu peux aussi invoquer une sous-compétence seule
(p. ex. « audite le logo de la Ville de X »).

## Architecture

```
.claude/skills/
├── prospection-municipale/          ORCHESTRATEUR — persona, règles dures, pipeline, priorisation
├── recherche-municipalites/         Étape 1 — liste des villes cibles (+ réf. MRC Montérégie)
├── audit-logo-municipal/            Étape 2 — grille de désuétude du logo (7 critères)
├── audit-site-web-municipal/        Étape 3 — grille de désuétude du site (10 critères) + site_audit.py
├── recherche-contact-municipal/     Étape 5 — DG / comms + courriel, ou démarche téléphonique
├── redaction-courriel-prospection/  Étape 6 — 3 gabarits (profils A/B/C) + arguments de vente
└── base-donnees-prospects/          Étape 7 — persistance data/prospects.json + prospect_db.py

data/                                Base de données des fiches (créée au 1er enregistrement)
```

### Le pipeline

1. **Cibler** les municipalités des MRC prioritaires.
2. **Auditer le logo** (7 critères : dégradés pré-2010, typo bitmap, iconographie
   cliché, palette non WCAG, incohérence des supports, pas de monochrome, pas de
   vectoriel).
3. **Auditer le site web** (10 critères : non responsive, HTTPS, CMS obsolète,
   WCAG, performance, cohérence avec le logo, contenu daté…).
4. **Prioriser** : `score = 2×critères_logo + 1×critères_site + 3 si incohérence`.
5. **Trouver le contact** (directeur général / responsable des communications) ou
   préparer la démarche téléphonique.
6. **Rédiger le courriel** personnalisé selon le profil de vente :
   - **A** — incohérence visuelle → cohérence & gouvernance de marque
   - **B** — logo techniquement inutilisable → actif technique manquant
   - **C** — image perçue dépassée → positionnement, attractivité, fierté locale
7. **Enregistrer** la fiche en base **avant** de passer à la suivante.

## Règles non négociables (encodées dans l'orchestrateur)

1. **Aucun envoi sans approbation humaine explicite.** Les skills *produisent* les
   courriels ; l'humain approuve et envoie.
2. **Sauvegarde avant de continuer** — chaque fiche est persistée avant la
   municipalité suivante.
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

Prospection B2G vers des coordonnées professionnelles publiques. Les courriels
respectent la **LCAP** (identification de l'expéditeur, mécanisme de retrait) et la
recherche de contacts respecte la **Loi 25**. Rien n'est envoyé sans validation.
