---
name: recherche-contact-municipal
description: >
  Identifie le décideur pertinent d'une municipalité pour une offre de refonte
  d'image de marque (directeur général, greffier-trésorier, ou responsable des
  communications) avec son nom, son titre et son courriel vérifiés et sourcés.
  À utiliser à l'étape 5 du pipeline de prospection. Si le contact est introuvable
  en ligne, fournit la démarche téléphonique recommandée pour l'obtenir. Mots-clés :
  contact municipal, directeur général, DG, greffier-trésorier, responsable des
  communications, courriel, coordonnées, personne-ressource.
---

# Recherche de contact municipal

## Objectif

Trouver, pour chaque prospect, **la bonne personne** à qui adresser le courriel,
avec des coordonnées **vérifiées et sourcées**. Ne jamais inventer un courriel ni
en deviner le format sans le confirmer.

## Cible : qui contacter (par ordre de pertinence)

1. **Responsable / directeur des communications** — interlocuteur naturel d'un
   mandat d'image de marque, lorsqu'il existe (surtout villes moyennes/grandes).
2. **Directeur(trice) général(e) (DG)** — décideur de facto dans la plupart des
   municipalités ; cible par défaut dans les petites municipalités sans service
   des communications.
3. **Greffier(ère)-trésorier(ère) / secrétaire-trésorier(ère)** — dans les très
   petites municipalités, cumule souvent la direction générale.
4. En dernier recours seulement : l'adresse générique `info@…` **avec** mention à
   l'attention de la personne nommée.

> Éviter d'écrire directement au maire ou aux conseillers pour une première
> approche commerciale : passer par l'appareil administratif (DG/comms) est la
> norme institutionnelle.

## Où chercher (sources, par fiabilité)

1. **Site officiel** — pages « Administration », « Nous joindre »,
   « Conseil municipal », « Services », « Communications ». Souvent le courriel
   nominatif y figure.
2. **Répertoire des municipalités du MAMH** — coordonnées officielles,
   parfois le nom du DG.
3. **Procès-verbaux / ordres du jour** du conseil (PDF sur le site) — le nom du
   DG et du greffier y apparaît presque toujours.
4. **LinkedIn** — pour confirmer le titre et le nom actuels (recouper avec le site).
5. **Bottin téléphonique municipal** en ligne, communiqués de presse.

## Vérification et format du courriel

- **Ne jamais fabriquer** un courriel. Si tu observes le format d'adresse pour
  d'autres employés (`prenom.nom@ville.qc.ca`), tu peux **proposer** l'adresse
  probable mais tu la marques `À VÉRIFIER (format déduit, non confirmé)`.
- Une adresse est **validée** seulement si elle est publiée telle quelle sur une
  source officielle. Note l'URL et la date.
- Consigne toujours : `nom`, `titre`, `courriel`, `statut_courriel`
  (`confirmé` | `déduit-à-vérifier` | `générique`), `source`.

## Si le contact est introuvable en ligne → démarche téléphonique

Ne pas bloquer : documenter la **démarche téléphonique recommandée** (procédure
et script détaillés dans `references/demarche-telephonique.md`). En résumé :

1. Appeler la ligne principale de l'hôtel de ville (numéro du site officiel / MAMH).
2. Demander : *« le nom et le courriel de la personne responsable des
   communications, ou à défaut de la direction générale »*.
3. Se présenter comme agence de design souhaitant transmettre une information —
   ton courtois, bref, sans argumentaire de vente au téléphone.
4. Consigner le nom, le titre et le courriel obtenus, avec la date de l'appel
   comme source (`source: appel téléphonique, 2026-07-02`).

Dans la fiche, si aucun appel n'a encore été fait, renseigne le bloc contact avec
`statut_courriel: "à obtenir par téléphone"` et joins le **script d'appel prêt à
l'emploi** — sans jamais passer l'appel automatiquement.

## Sortie (bloc `contact` de la fiche)

```json
{
  "nom": "Prénom Nom",
  "titre": "Directrice générale",
  "courriel": "prenom.nom@ville.qc.ca",
  "statut_courriel": "confirmé",
  "telephone": "450-000-0000 poste 000",
  "source": "https://ville.qc.ca/administration (consulté 2026-07-02)",
  "demarche_telephonique": null
}
```

Si introuvable :

```json
{
  "nom": "À obtenir",
  "titre": "Direction générale (présumé)",
  "courriel": null,
  "statut_courriel": "à obtenir par téléphone",
  "telephone": "450-000-0000",
  "source": "Répertoire MAMH (consulté 2026-07-02)",
  "demarche_telephonique": "Voir script d'appel — demander nom + courriel du responsable des communications ou du DG."
}
```

## Conformité

Cette recherche vise des **coordonnées professionnelles publiques** de titulaires
de charges municipales, à des fins de prospection B2G légitime. Respecter la Loi 25
(protection des renseignements personnels au Québec) et la LCAP (anti-pourriel).
Ce skill ne fait que **rechercher et consigner** le contact ; toute prise de
contact ultérieure (par l'utilisateur, hors de cet outil) devra respecter ces
règles : identification claire de l'expéditeur et mécanisme de retrait.
