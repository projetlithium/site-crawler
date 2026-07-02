# Démarche téléphonique — obtenir le contact décisionnel

À utiliser lorsque le nom ou le courriel du DG / responsable des communications
est **introuvable en ligne**. Claude **ne passe jamais l'appel** : il prépare la
démarche et le script ; l'appel est fait par un humain, puis le résultat est
consigné dans la fiche avec la date de l'appel comme source.

## Avant d'appeler
- Récupérer le **numéro principal** de l'hôtel de ville (site officiel ou
  Répertoire MAMH).
- Noter les **heures d'ouverture** (bureaux municipaux, généralement lun–ven,
  parfois fermés le vendredi après-midi).
- Avoir sous la main le nom de la municipalité, le motif (transmettre une
  information à la personne responsable des communications).

## Objectif de l'appel
Obtenir **trois éléments** seulement :
1. Le **nom** de la personne responsable des communications (ou, à défaut, du DG).
2. Son **titre** exact.
3. Son **courriel** direct (ou l'adresse à privilégier).

## Script d'appel (réceptionniste)

> « Bonjour, [Prénom Nom] de [nom de l'agence]. Nous sommes une agence de design
> spécialisée en image de marque pour le milieu municipal. J'aimerais transmettre
> une information à la personne responsable des communications de la municipalité.
> Pourriez-vous me confirmer **son nom** et **son courriel**, s'il vous plaît ?
> — Et si les communications sont gérées par la direction générale, ce serait la
> personne appropriée ? »

Points de conduite :
- **Ton courtois et bref.** Aucun argumentaire de vente au téléphone : on cherche
  seulement le bon contact.
- Si on demande la raison : *« Je souhaite lui faire parvenir un courriel de
  présentation ; je préfère l'adresser directement à la bonne personne. »*
- Si on refuse de donner le courriel : demander de **transférer** l'appel ou de
  **transmettre** nos coordonnées, et noter le nom malgré tout.
- Remercier et confirmer l'orthographe du nom et du courriel (les faire épeler).

## Après l'appel — consignation
Mettre à jour le bloc `contact` de la fiche :
- `nom`, `titre`, `courriel`, `telephone`
- `statut_courriel: "confirmé"` (obtenu de vive voix)
- `source: "appel téléphonique, AAAA-MM-JJ"`
- `demarche_telephonique: null` (résolue)

Si le contact reste introuvable après l'appel, garder
`statut_courriel: "à obtenir"` et noter la prochaine étape (rappeler, écrire à
`info@…` à l'attention de la direction générale).

## Cadre horaire suggéré
- Meilleurs créneaux : mardi–jeudi, 9 h–11 h ou 13 h 30–16 h.
- Éviter les lundis matin, les vendredis après-midi et les périodes de séance du
  conseil (souvent début de soirée en début de mois).
