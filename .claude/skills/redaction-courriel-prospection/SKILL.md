---
name: redaction-courriel-prospection
description: >
  Rédige un courriel de prospection personnalisé, professionnel et institutionnel,
  destiné au décideur d'une municipalité, adapté au niveau et au type de désuétude
  observé (incohérence visuelle / logo techniquement inutilisable / image perçue
  dépassée). À utiliser à l'étape 6 du pipeline. Sélectionne le bon gabarit,
  intègre les constats sourcés de l'audit, et produit un brouillon À SOUMETTRE POUR
  APPROBATION — jamais envoyé. Mots-clés : courriel de prospection, approche
  commerciale, ton institutionnel, refonte de logo, argumentaire de vente, B2G.
---

# Rédaction du courriel de prospection

## Objectif

Produire, pour chaque prospect, **un courriel prêt à approuver** : personnalisé,
factuel, respectueux, calibré selon le **profil de vente** dominant. Le courriel
est **soumis à l'utilisateur**, jamais envoyé (règle dure de l'orchestrateur).

## Choisir le gabarit selon le profil (issu des audits)

| Profil | Problème dominant | Gabarit | Angle |
|---|---|---|---|
| **A** | Incohérence visuelle entre supports | `templates/courriel-incoherence-visuelle.md` | Cohérence & gouvernance de marque |
| **B** | Logo techniquement inutilisable | `templates/courriel-logo-inutilisable.md` | Actif technique manquant, blocage opérationnel |
| **C** | Image perçue dépassée | `templates/courriel-image-depassee.md` | Positionnement, attractivité, fierté locale |

L'argumentaire détaillé par profil est dans `references/arguments-de-vente.md`.

## Règles de personnalisation (obligatoires)

Un courriel générique est un échec. Chaque courriel doit :

1. **Nommer la personne** et son titre exact (« Madame la Directrice générale »,
   ou « Bonjour Madame Nom »).
2. **Citer 1–2 constats précis et vérifiables** issus des audits (ex. *« la
   version du logo sur vos véhicules diffère de celle du site »*), sans jamais
   humilier ni juger durement — on décrit un **enjeu**, pas un défaut honteux.
3. **Relier le constat à un bénéfice concret** pour la municipalité (image,
   cohérence, coûts d'usage, accessibilité, fierté citoyenne).
4. **Proposer une action légère** : un court échange, l'envoi d'un mini-diagnostic
   visuel gratuit — pas une offre chiffrée d'emblée.
5. Rester **court** (150–220 mots), scannable, une seule idée par paragraphe.

## Ton et registre

- Institutionnel, vouvoiement, français québécois soigné.
- Respectueux du mandat public : la municipalité gère l'argent des citoyens ;
  l'angle est le **service rendu**, jamais la critique gratuite.
- Zéro jargon d'agence (« brand equity », « rebranding disruptif ») : parler
  d'**image**, de **cohérence**, d'**identité visuelle**, de **logo utilisable**.
- Pas de fausse urgence, pas de superlatifs, pas d'emojis.

## Conformité anti-pourriel (LCAP) — à inclure dans chaque courriel

- **Objet** honnête et non trompeur.
- **Identification claire** de l'expéditeur : nom de l'agence, personne,
  coordonnées postales/téléphoniques réelles.
- **Mécanisme de retrait** simple (« Si vous préférez ne pas être recontacté, un
  mot suffit et nous cesserons tout suivi. »).
- Ne pas insérer de pièce jointe lourde ni de lien de traçage agressif.

## Sortie (bloc `courriel_propose` de la fiche)

```json
{
  "profil": "A",
  "objet": "Cohérence de l'identité visuelle de la Ville de … — court échange ?",
  "corps": "Madame la Directrice générale,\n\n…",
  "constats_cites": ["Version du logo différente entre le site et les véhicules"],
  "appel_a_action": "Proposer un mini-diagnostic visuel de 1 page, sans engagement",
  "statut": "EN ATTENTE D'APPROBATION"
}
```

## Rappels
- **Jamais** d'envoi, de brouillon envoyable, ni de planification d'envoi sans
  approbation humaine explicite.
- Chaque constat cité doit exister dans `audit_logo`/`audit_site` avec sa source.
- Remplacer **tous** les champs entre crochets `[…]` des gabarits ; un crochet
  résiduel = courriel non prêt.
- Adapter la longueur et la fermeté au niveau de désuétude : plus le problème est
  sérieux et documenté, plus on peut être direct — toujours avec tact.
