# Schéma d'une fiche prospect

Une fiche = un objet JSON. Les champs **obligatoires** sont marqués ⬤ ; le script
`prospect_db.py` refuse un `add` s'ils manquent. Les autres sont recommandés.

```json
{
  "municipalite": "Cowansville",                     // ⬤ nom officiel
  "mrc": "Brome-Missisquoi",                          // ⬤
  "population": {"valeur": 14000, "annee": 2024, "source": "Décret de population 2024"},
  "site_officiel": "https://www.cowansville.qc.ca",

  "score": 11,                                        // ⬤ score de potentiel (voir orchestrateur)
  "profil": "A",                                      // ⬤ A | B | C (profil de vente dominant)

  "audit_logo": {                                     // recommandé
    "criteres_coches": [1, 3, 5],
    "score_logo": 3,
    "vectoriel_trouve": false,
    "constats": [
      {"critere": 1, "constat": "Dégradé + ombre portée", "source": "https://… (2026-07-02)"}
    ],
    "sources": ["https://…", "https://fr.wikipedia.org/…"]
  },

  "audit_site": {                                     // recommandé
    "url": "https://www.cowansville.qc.ca",
    "criteres_coches": [1, 3, 8, 9],
    "score_site": 4,
    "bonus_incoherence": true,
    "signaux_auto": {"https": false, "viewport": false, "copyright": "2011"},
    "constats": [
      {"critere": 8, "constat": "Le site reprend le logo daté", "source": "https://… (2026-07-02)"}
    ],
    "sources": ["https://www.cowansville.qc.ca"]
  },

  "contact": {                                        // ⬤ (objet requis)
    "nom": "Prénom Nom",
    "titre": "Directrice générale",
    "courriel": "prenom.nom@ville.qc.ca",
    "statut_courriel": "confirmé",                    // confirmé | déduit-à-vérifier | générique | à obtenir
    "telephone": "450-000-0000 poste 000",
    "source": "https://ville.qc.ca/administration (2026-07-02)",
    "demarche_telephonique": null
  },

  "courriel_propose": {                               // recommandé
    "profil": "A",
    "objet": "…",
    "corps": "Madame la Directrice générale,\n\n…",
    "constats_cites": ["…"],
    "appel_a_action": "Mini-diagnostic 1 page",
    "statut": "EN ATTENTE D'APPROBATION"
  },

  "sources": ["https://…", "https://…"],              // sources globales de la fiche
  "statut": "À approuver",                            // ⬤ À approuver | Approuvé | Envoyé | Écarté
  "notes": "Éléments À VÉRIFIER, historique d'appels, etc."
}
```

## Champs gérés automatiquement par le script
- `date_creation` — ajoutée au premier `add`.
- `date_maj` — mise à jour à chaque `add` ultérieur (upsert).

## Valeurs contrôlées
- `profil` ∈ { `A`, `B`, `C` }.
- `statut` ∈ { `À approuver`, `Approuvé`, `Envoyé`, `Écarté` } — **`À approuver`**
  par défaut ; ne change que sur instruction humaine.
- `contact.statut_courriel` ∈ { `confirmé`, `déduit-à-vérifier`, `générique`,
  `à obtenir` }.

## Rappels d'intégrité
- Chaque `constat` porte une **source** (URL + date) ou le marqueur `À VÉRIFIER`.
- `score` doit être cohérent avec la formule de l'orchestrateur
  (`2×logo + 1×site + bonus_incoherence`).
- Ne jamais inscrire un courriel de contact non confirmé sans
  `statut_courriel: "déduit-à-vérifier"` ou `"à obtenir"`.
