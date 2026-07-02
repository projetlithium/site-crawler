---
name: base-donnees-prospects
description: >
  Enregistre, valide, met à jour et exporte les fiches prospect de la prospection
  municipale dans data/prospects.json via un script Python sans dépendances. À
  utiliser à l'étape 7 du pipeline : la fiche de chaque municipalité DOIT être
  sauvegardée ici avant de passer à la suivante. Fournit le schéma de la fiche et
  les commandes add / get / list / export-csv / validate. Mots-clés : base de
  données, fiche prospect, sauvegarde, persistance, CRM, export CSV, schéma.
---

# Base de données des prospects

## Rôle

Persister la **fiche prospect validée** de façon vérifiable et durable. C'est le
point d'application de la règle dure **« sauvegarde avant de conclure »** : on ne
présente pas la livraison finale — ni n'entame une autre cible — tant que la fiche
courante n'est pas enregistrée ici.

## Emplacement et format

- Fichier : `data/prospects.json` (à la racine du dépôt), créé au premier `add`.
- Format : liste JSON de fiches, une par municipalité. Clé d'unicité :
  `municipalite` (insensible à la casse) → un second `add` **met à jour** la fiche
  existante (upsert) plutôt que de la dupliquer.
- Script : `scripts/prospect_db.py` — **Python 3, bibliothèque standard uniquement**.

## Schéma de la fiche

Le schéma complet et annoté est dans `references/schema-prospect.md`. Champs
**obligatoires** : `municipalite`, `mrc`, `score`, `profil`, `contact`, `statut`.
Le script **refuse** un ajout si un champ obligatoire manque.

## Commandes

Depuis la racine du dépôt :

```bash
# Valider une fiche (JSON via fichier) sans l'enregistrer
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py validate fiche.json

# Ajouter / mettre à jour une fiche (upsert par nom de municipalité)
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py add fiche.json

# Ajouter via stdin (utile pour un JSON généré à la volée)
echo '{...}' | python .claude/skills/base-donnees-prospects/scripts/prospect_db.py add -

# Consulter une fiche
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py get "Cowansville"

# Lister toutes les fiches (résumé trié par score décroissant)
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py list

# Exporter un tableau récapitulatif pour révision humaine
python .claude/skills/base-donnees-prospects/scripts/prospect_db.py export-csv data/prospects.csv
```

Options utiles : `--db <chemin>` pour cibler un autre fichier de base ;
`--json` sur `get`/`list` pour la sortie machine.

## Procédure d'enregistrement (étape 7)

1. Assembler la fiche à partir des sorties des étapes 2–6 (audits, contact,
   courriel).
2. `validate` la fiche → corriger toute erreur signalée.
3. `add` la fiche → confirmer le message « Fiche enregistrée/mise à jour ».
4. Seulement ensuite, présenter la livraison finale (ou, si l'utilisateur le
   demande, traiter une autre cible unique).

## Garde-fous

- Le champ `statut` vaut **`À approuver`** par défaut à l'enregistrement. Il ne
  passe à `Approuvé` / `Envoyé` que sur **instruction humaine explicite** — le
  script n'envoie **rien** ; il ne fait que stocker.
- Le champ `courriel_propose.statut` reste **`EN ATTENTE D'APPROBATION`** tant que
  l'utilisateur n'a pas approuvé.
- Toute donnée non confirmée doit rester marquée `À VÉRIFIER` dans la fiche ; le
  script ne « nettoie » pas ces marqueurs.
