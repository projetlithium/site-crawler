---
name: recherche-municipalites
description: >
  Constitue et documente la liste des municipalités candidates à la prospection,
  en Montérégie, avec priorité aux MRC de Brome-Missisquoi et de La Haute-Yamaska.
  À utiliser à l'étape 1 du pipeline de prospection municipale, ou seul pour
  dresser/valider une liste de villes cibles avec leur population, leur MRC et
  l'URL de leur site officiel. Mots-clés : liste de municipalités, MRC,
  Montérégie, ciblage, territoire, population, site officiel.
---

# Recherche de municipalités candidates

## Objectif

Produire une liste **vérifiable** de municipalités candidates, avec pour chacune
les données de cadrage nécessaires aux étapes suivantes du pipeline.

## Périmètre et priorité

1. **Priorité 1** — MRC de **Brome-Missisquoi**.
2. **Priorité 2** — MRC de **La Haute-Yamaska**.
3. **Élargissement** — autres MRC de la **Montérégie** uniquement si le TOP 10
   n'est pas atteint avec les priorités 1 et 2.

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

Une liste structurée transmise à l'orchestrateur, prête pour l'audit :

```
- Municipalité | MRC | Population (année, source) | Site officiel | Notes de qualification
```

N'attribue **aucun score** ici — l'audit (étapes 2–3) et la priorisation
(étape 4) s'en chargent. Ta responsabilité est l'**exhaustivité et l'exactitude**
du bassin de candidates.
