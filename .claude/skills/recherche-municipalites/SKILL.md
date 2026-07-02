---
name: recherche-municipalites
description: >
  Confirme et documente LA municipalité cible d'une prospection (statut officiel,
  MRC, population, URL du site), en Montérégie, priorité aux MRC de Brome-Missisquoi
  et de La Haute-Yamaska. Si aucune municipalité n'est nommée, propose une courte
  liste de candidates plausibles pour que l'utilisateur en choisisse une. À utiliser
  à l'étape 1 du pipeline de prospection municipale. Mots-clés : municipalité cible,
  MRC, Montérégie, ciblage, territoire, population, site officiel.
---

# Recherche de municipalités candidates

## Objectif

Le pipeline fonctionne en **mode mono-cible** : on traite **une** municipalité par
exécution. Ce skill sert donc à :

- **Confirmer** la municipalité nommée par l'utilisateur (statut officiel, MRC,
  population, URL du site) avec des données **vérifiables et sourcées** ; ou
- **Proposer une courte liste** (3–5) de candidates plausibles des MRC
  prioritaires si aucune n'est nommée, pour que l'utilisateur en **choisisse une**.

Une seule cible est ensuite transmise aux étapes 2–8.

## Périmètre et priorité

1. **Priorité 1** — MRC de **Brome-Missisquoi**.
2. **Priorité 2** — MRC de **La Haute-Yamaska**.
3. **Élargissement** — autres MRC de la **Montérégie** seulement si aucune cible
   pertinente ne ressort des priorités 1 et 2.

Le fichier `references/mrc-monteregie.md` liste les municipalités connues de ces
MRC comme point de départ. **Ce n'est pas une source primaire** : confirme chaque
entrée (existence, statut, population, site officiel) auprès d'une source à jour.

## Données à collecter par municipalité

Pour chaque candidate, renseigne :

- `municipalite` — nom officiel (respecter accents et statut : Ville de…,
  Municipalité de…, Canton de…).
- `mrc` — MRC de rattachement.
- `population` — dernier décompte disponible (préciser l'année et la source :
  décret de population du MAMH, ou recensement Statistique Canada).
- `site_officiel` — URL du site municipal (vérifiée, HTTPS si disponible).
- `sources` — pour chaque donnée, l'URL consultée + la date.

## Sources recommandées (par ordre de fiabilité)

1. **Répertoire des municipalités du MAMH** (Ministère des Affaires municipales
   et de l'Habitation) — statut officiel, MRC, coordonnées.
2. **Décret de population** annuel du gouvernement du Québec — population de
   référence.
3. **Site officiel** de la municipalité — logo, site à auditer, coordonnées.
4. **Wikipédia** (FR) — utile pour recouper population, historique du logo et
   trouver un fichier vectoriel ; à **recouper**, jamais comme source unique.
5. **Site de la MRC** — liste des municipalités membres.

Utilise `WebSearch` / `WebFetch` pour confirmer chaque donnée. Note toujours la
date de consultation ; les données municipales changent (fusions, regroupements
de services de communication, refontes récentes déjà faites).

## Filtres de qualification (éliminer les non-prospects)

Écarte, en le justifiant, toute municipalité qui :

- a **déjà refait** son logo récemment (chercher « nouvelle image de marque »,
  « nouveau logo » + nom de la ville + année) ;
- est **trop petite** pour porter un mandat (souvent < ~1 500 hab. sans budget
  communication dédié) — à noter comme « faible priorité », pas éliminée d'office ;
- est en **regroupement/fusion** en cours (identité en transition).

## Sortie

**Cas 1 — municipalité nommée :** la fiche de cadrage de la **cible unique**,
transmise à l'orchestrateur pour l'audit :

```
Municipalité | MRC | Population (année, source) | Site officiel | Notes de qualification
```

**Cas 2 — aucune municipalité nommée :** une courte liste (3–5) de candidates au
même format, **présentée à l'utilisateur pour qu'il en choisisse une**. Ne pas
lancer l'audit tant qu'une seule cible n'est pas retenue.

N'attribue **aucun score** ici — l'audit (étapes 2–3) et la qualification
(étape 4) s'en chargent. Ta responsabilité est l'**exactitude** des données de
cadrage de la cible.
