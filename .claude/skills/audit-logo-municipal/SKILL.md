---
name: audit-logo-municipal
description: >
  Évalue le logo officiel d'une municipalité selon une grille de désuétude en 7
  critères et produit un verdict scoré, justifié et sourcé. À utiliser à l'étape 2
  du pipeline de prospection, ou seul pour diagnostiquer un logo municipal fourni
  (image ou URL). Détecte : dégradés/ombres/biseaux pré-2010, typographie bitmap,
  iconographie cliché, palette non accessible (WCAG), incohérence entre supports,
  absence de version monochrome/numérique, absence de fichier vectoriel. Mots-clés :
  audit de logo, logo désuet, refonte identitaire, WCAG, vectoriel, monochrome.
---

# Audit de logo municipal

## Objectif

Statuer, pour une municipalité, si son logo est **désuet** au sens de la grille
ci-dessous, avec un **score**, les **critères cochés** et une **source par
constat**. Aucune affirmation sans preuve consultable.

## Entrées

- Le **logo** : idéalement le fichier ou une capture depuis le site officiel ;
  sinon la meilleure image disponible (Wikipédia, réseaux sociaux, en-tête du site).
- Le contexte multi-supports : site web, véhicules municipaux, panneaux,
  documents officiels (PDF, avis publics), en-têtes de lettre.

Si un logo image est fourni par l'utilisateur, **analyse-le directement**. Sinon,
va le chercher via `WebFetch`/`WebSearch` sur le site officiel puis Wikipédia.

## Grille de désuétude (7 critères)

Coche chaque critère **rempli**, avec sa justification et sa source. Le détail
opérationnel de chaque test est dans `references/grille-criteres-logo.md`.

1. **Style pré-2010** — dégradés lourds, ombres portées, biseaux, effets de relief
   ou 3D, reflets « web 2.0 ».
2. **Typographie déficiente** — bitmap, non vectorielle, ou illisible sous 100 px ;
   polices système déformées, contour manuel, faux gras.
3. **Iconographie générique ou cliché** — engrenage, épis de blé, ruban, feuille
   d'érable stylisée années 90, soleil levant, blason surchargé indistinct.
4. **Palette non accessible** — contraste insuffisant (non conforme **WCAG AA**),
   couleurs délavées ou criardes, dépendance à la couleur seule pour l'information.
5. **Incohérence entre supports** — le logo diffère (version, couleurs,
   proportions) entre site, véhicules, papeterie et panneaux.
6. **Absence de version monochrome / déclinaison numérique** — pas de version
   1 couleur, pas de favicon propre, pas de variante pour fond foncé/petit format.
7. **Introuvable en vectoriel** — aucun SVG/EPS/PDF vectoriel sur le site officiel
   ni sur Wikipédia ; seulement des JPEG/PNG basse résolution, souvent avec
   artefacts de compression.

## Scoring

- `critères_logo_cochés` = nombre de critères remplis (0–7).
- Un prospect valable coche **≥ 2** critères logo, **ou** ≥ 2 critères combinés
  logo + site (voir orchestrateur).
- Le score logo pèse **×2** dans le score global (voir orchestrateur, étape 4).

## Rattachement au profil de vente

Traduis le résultat en profil dominant (utile pour le courriel) :

- Critères **1 + 3** (voire 4) prépondérants → **Profil C : image perçue dépassée**.
- Critères **2 + 6 + 7** prépondérants → **Profil B : logo techniquement inutilisable**.
- Critère **5** présent avec logo décliné différemment partout → **Profil A :
  incohérence visuelle**.

Un prospect peut cumuler ; retiens le profil **dominant** pour l'angle du courriel.

## Sortie (bloc `audit_logo` de la fiche)

```json
{
  "criteres_coches": [1, 3, 5],
  "score_logo": 3,
  "profil_suggere": "C",
  "constats": [
    {"critere": 1, "constat": "Dégradé bleu→cyan + ombre portée sur le lettrage", "source": "https://…/ (consulté 2026-07-02)"},
    {"critere": 3, "constat": "Feuille d'érable stylisée + ruban ondulé", "source": "https://…/ (consulté 2026-07-02)"},
    {"critere": 5, "constat": "Version site ≠ version sur les véhicules (photo Facebook)", "source": "https://…/ (consulté 2026-07-02)"}
  ],
  "vectoriel_trouve": false,
  "sources": ["https://site-officiel/…", "https://fr.wikipedia.org/…"]
}
```

## Règles de rigueur

- **Une source par constat.** Pas de « semble », « probablement » sans preuve
  visible ; sinon marquer `À VÉRIFIER`.
- Distingue **logo officiel actuel** et logos historiques/événementiels (150e,
  festivals) : n'audite que l'identité **officielle en usage**.
- Si tu ne trouves **aucune** image exploitable, ne devine pas : signale-le et
  recommande une vérification manuelle (téléphone à la mairie pour obtenir la
  charte graphique).
