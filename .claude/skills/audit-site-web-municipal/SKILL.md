---
name: audit-site-web-municipal
description: >
  Évalue le site web officiel d'une municipalité selon une grille de désuétude en
  10 critères (responsive, HTTPS, CMS obsolète, accessibilité WCAG, performance,
  cohérence avec le logo, contenu daté) et produit un verdict scoré et sourcé. À
  utiliser à l'étape 3 du pipeline de prospection, ou seul pour diagnostiquer un
  site municipal. Peut s'appuyer sur le script scripts/site_audit.py pour extraire
  automatiquement des signaux techniques. Mots-clés : audit de site web, site
  désuet, responsive, mobile, WCAG accessibilité, HTTPS, refonte web, crawler.
---

# Audit de site web municipal

## Objectif

Statuer si le **site web officiel** d'une municipalité est désuet, avec un
**score**, des **critères cochés** et une **source par constat**. Le site est le
second volet du mandat de refonte et, lorsqu'il affiche le logo désuet tel quel,
la **preuve la plus visible** de l'incohérence — d'où le bonus d'incohérence dans
le score global.

## Entrées

- L'**URL** du site officiel (fournie par `recherche-municipalites`).
- Optionnel mais recommandé : la sortie de `scripts/site_audit.py <url>`, qui
  extrait des signaux techniques objectifs (voir plus bas).

## Outil d'extraction de signaux (semi-automatique)

Le script `scripts/site_audit.py` récupère la page d'accueil (stdlib Python, aucune
dépendance) et rapporte des signaux **factuels** à interpréter :

```
python .claude/skills/audit-site-web-municipal/scripts/site_audit.py https://www.exemple.qc.ca
```

Il rapporte notamment : présence de **HTTPS** et redirection, balise **viewport**
(responsive), balise **generator**/indices de CMS, mise en page en **tableaux**,
année du **copyright** en pied de page, nombre d'images sans attribut `alt`, poids
approximatif du HTML, présence d'un **favicon**. Ces signaux **appuient** les
constats mais ne remplacent pas ton jugement visuel.

> Le script fait une requête réseau réelle. S'il échoue (blocage, hors ligne),
> réalise l'audit manuellement via `WebFetch` et note-le.

## Grille de désuétude (10 critères)

Détail opérationnel dans `references/grille-criteres-site.md`.

1. **Non responsive / pas d'adaptation mobile** — largeur fixe, pas de balise
   `viewport`, pas de media queries ; site inutilisable au téléphone.
2. **Mise en page datée** — layout en `<table>`, colonnes rigides, largeur fixe
   ~960 px, esthétique pré-2015.
3. **Pas de HTTPS / sécurité déficiente** — site en HTTP, certificat absent/expiré,
   formulaires non sécurisés.
4. **CMS obsolète ou artisanal** — signatures de vieux Joomla/DotNetNuke/FrontPage,
   HTML fait main, `generator` daté, extensions `.asp`/`.cfm` anciennes.
5. **Typographie et hiérarchie faibles** — polices système uniquement, pas de
   hiérarchie visuelle, corps de texte dense et illisible.
6. **Accessibilité déficiente (WCAG)** — images sans `alt`, contrastes faibles,
   navigation clavier absente, PDF non balisés comme seule source d'information.
7. **Performance médiocre** — page lourde, images non optimisées/surdimensionnées,
   temps de chargement élevé.
8. **Incohérence avec le logo / la marque** — le site affiche une version du logo
   différente des autres supports, ou reprend un logo déjà jugé désuet
   (déclenche le **bonus d'incohérence** au score global).
9. **Contenu daté / abandonné** — copyright figé sur une année ancienne, dernières
   actualités remontant à > 12 mois, mentions périmées.
10. **Absence d'éléments numériques de base** — pas de favicon propre, pas de
    métadonnées de partage (Open Graph), pas de version mobile de la navigation.

## Scoring

- `critères_site_cochés` = nombre de critères remplis (0–10).
- Le score site pèse **×1** dans le score global (voir orchestrateur, étape 4).
- **Bonus d'incohérence (+3)** si le critère 8 est confirmé (logo désuet visible
  tel quel sur le site) — c'est l'argument de vente le plus fort.

## Sortie (bloc `audit_site` de la fiche)

```json
{
  "url": "https://www.exemple.qc.ca",
  "criteres_coches": [1, 3, 8, 9],
  "score_site": 4,
  "bonus_incoherence": true,
  "signaux_auto": {"https": false, "viewport": false, "copyright": "2011", "cms": "Joomla 1.5 (indice)"},
  "constats": [
    {"critere": 1, "constat": "Aucune balise viewport ; largeur fixe 960px", "source": "site_audit.py + inspection (2026-07-02)"},
    {"critere": 8, "constat": "En-tête du site = logo à dégradé identique à l'audit logo", "source": "https://…/ (2026-07-02)"}
  ],
  "sources": ["https://www.exemple.qc.ca"]
}
```

## Règles de rigueur

- Chaque critère coché a un **constat sourcé** (sortie du script, capture, ou URL).
- Ne pas confondre **lenteur réseau ponctuelle** et vraie contre-performance :
  recouper si possible.
- Le critère 8 est **central** : toujours vérifier si le logo audité à l'étape 2
  apparaît tel quel sur le site — c'est le pont entre les deux audits.
