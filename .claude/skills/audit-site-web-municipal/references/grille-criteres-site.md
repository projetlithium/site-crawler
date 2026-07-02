# Grille détaillée — Critères de désuétude d'un site web municipal

Chaque critère est **coché** seulement avec un constat observable et sourçable
(sortie de `site_audit.py`, capture d'écran, ou URL + date).

---

## Critère 1 — Non responsive / pas d'adaptation mobile
- Absence de `<meta name="viewport">` (signal direct de `site_audit.py`).
- Largeur fixe, pas de recalcul en dessous de ~768 px.
- Test manuel : réduire la fenêtre / mode mobile des outils de développement.
**Coché si :** le site ne s'adapte pas au mobile.

## Critère 2 — Mise en page datée
- Structure en `<table>` pour la mise en page (signal de `site_audit.py`).
- Largeur fixe ~960 px centrée, marges latérales grises.
- Boutons biseautés, dégradés d'interface, coins « web 2.0 ».
**Coché si :** l'esthétique et la structure sont manifestement pré-2015.

## Critère 3 — Pas de HTTPS / sécurité déficiente
- URL en `http://` sans redirection vers `https://` (signal de `site_audit.py`).
- Certificat expiré ou avertissement du navigateur.
- Formulaires (demandes, paiements) transmis en clair.
**Coché si :** le site n'impose pas HTTPS.

## Critère 4 — CMS obsolète ou artisanal
- `<meta name="generator">` révélant une version ancienne (Joomla 1.x, vieux
  DotNetNuke, Microsoft FrontPage, WordPress très ancien).
- Extensions d'URL datées (`.asp`, `.cfm`), chemins `/templates/` typés.
- HTML fait main, code non structuré, absence de CMS identifiable.
**Coché si :** la plateforme est obsolète ou bricolée.

## Critère 5 — Typographie et hiérarchie faibles
- Uniquement des polices système (Arial/Times), aucune police de marque.
- Pas de hiérarchie (titres, sous-titres, corps indistincts).
- Murs de texte, interlignage serré, justification rigide.
**Coché si :** la lecture est pénible faute de hiérarchie typographique.

## Critère 6 — Accessibilité déficiente (WCAG)
- Images sans attribut `alt` (compte approximatif via `site_audit.py`).
- Contrastes texte/fond sous les seuils WCAG AA.
- Navigation impossible au clavier ; information clé enfermée dans des PDF non
  balisés (avis, règlements) sans équivalent HTML.
**Coché si :** des manquements WCAG AA nets sont observés.

## Critère 7 — Performance médiocre
- Images non optimisées / surdimensionnées, poids de page élevé.
- HTML volumineux (signal approximatif de `site_audit.py`).
- Chargement lent reproductible.
**Coché si :** la page est nettement contre-performante (recouper la mesure).

## Critère 8 — Incohérence avec le logo / la marque  ⭐ (déclenche le bonus)
- Le site affiche une version du logo différente des véhicules / panneaux /
  papeterie.
- Le site reprend **tel quel** le logo déjà jugé désuet à l'étape 2.
- Couleurs du site sans rapport avec la palette de la marque.
**Coché si :** incohérence confirmée. **Déclenche le bonus d'incohérence (+3)**
au score global — argument de vente le plus fort.

## Critère 9 — Contenu daté / abandonné
- Copyright figé sur une année ancienne en pied de page (signal de `site_audit.py`).
- Dernière actualité / dernier avis > 12 mois.
- Informations périmées (élus, horaires, événements passés en évidence).
**Coché si :** le site donne des signes visibles d'abandon éditorial.

## Critère 10 — Absence d'éléments numériques de base
- Pas de favicon propre (signal de `site_audit.py`).
- Pas de métadonnées Open Graph (partage social cassé).
- Navigation non adaptée au mobile (menu non repliable).
**Coché si :** les fondamentaux numériques modernes manquent.

---

## Rappels
- Le **critère 8** est le pont avec l'audit logo : toujours le vérifier.
- Dater chaque consultation ; noter la commande `site_audit.py` exécutée.
- Les signaux automatiques sont des **indices**, pas des verdicts : confirmer
  visuellement avant de cocher.
