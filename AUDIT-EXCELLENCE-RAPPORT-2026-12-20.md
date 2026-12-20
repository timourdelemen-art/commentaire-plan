# Rapport d’audit d’excellence — 20 décembre 2026

Premier passage du protocole `AUDIT-EXCELLENCE.md` sur le site entier (406 pages construites).

## Bilan

- Avant corrections : 88 erreurs et 88 points à revoir (après réglage des faux positifs du script : 11 erreurs).
- Après corrections : **0 erreur**, 26 points à revoir examinés ci-dessous.

## Corrections faites

- **Citation inexacte** : « faire la sucrée » → « faisait la sucrée » (Femme et chatte).
- **Transitions en « suffit-elle »** réécrites en vraies questions : Baudelaire (« Le Joujou du pauvre »), Rousseau (« Voyager à pied »).
- **Problématique de l’en-tête** alignée sur celle de l’introduction : Fontenelle, Graffigny, Musset (Perdican).
- **Terme de méthode retiré** dans les fonctions de phrases : Mon rêve familier.
- **Meta descriptions** : 4 pages qui n’en avaient pas (deux pages de philosophie, Pascal, Platon) ; 46 descriptions trop longues ramenées à 124-165 caractères, dont les 29 pages de dissertation (gabarit corrigé dans `scripts/dissertation-sujets/gen_pages_sujet.py`), l’accueil du brevet (`gen_brevet_accueil.py`) et le laboratoire de philosophie (`build-philo-boussole.js`) ; mentions légales et méthode du brevet complétées.
- **Procédés reliés au Petit manuel** : 42 liens ajoutés dans 15 commentaires, sur des procédés déjà nommés par la copie (texte visible inchangé, vérifié par script).
- **Phrase trop longue** scindée (Mon rêve familier).
- **Page cassée** : « Choisir la troisième partie » (`philosophie-choisir-resolution.html`) ne fonctionnait plus, car `philosophie-resolution-exercices-data.js` commençait par quatre déclarations `export const` empilées (introduites par la PR #335). Fichier réparé ; le script contrôle désormais la syntaxe de tous les fichiers `.js` publiés.

## Points à revoir : décisions

- **Brièveté des commentaires (1 347 à 1 518 mots)** : sept commentaires et deux commentaires de méthode dépassent le repère de 1 300 mots, de 4 à 17 %. À reprendre en priorité au-delà de 1 450 mots : Baudelaire (1 518), La Fontaine (1 485), Corneille-Don Diègue (1 449). Les autres sont acceptés en l’état.
- **Dissertations Verlaine (« métal vierge et neuf », « souffle »)** : 1 444 et 1 545 mots, sous-parties de 5 à 7 phrases, alors que la règle des dissertations à 20 (`AGENTS.md`, § 7) demande trois ou quatre phrases. **À réécrire** : prochaine reprise prioritaire.
- **Procédés (6 copies sous le repère de trois liens)** : Ajar, Cioran, Graffigny, Proust, Rimbaud, La Fontaine analysent surtout la syntaxe, l’énonciation et la composition ; nommer des figures pour atteindre le repère ferait une liste de procédés. Accepté.
- **Redites** : « à l’état pur » chez Cioran (microlecture d’une seule phrase : la reprise est inévitable) ; « Leurs culs en rond » chez Rimbaud (quatre emplois, chacun pour une analyse distincte : métrique, trivialité, écho final). Accepté.

- **Lecture d’excellence de la page réparée « Choisir la troisième partie »** : la proposition retenue est toujours bien plus longue que les deux autres, ce que `AGENTS.md` (§ 2) interdit. **À reprendre** : égaliser les longueurs dans `philosophie-resolution-exercices-data*.js`.

## Détail du dernier passage du script


## ERREUR

## À REVOIR

### brièveté (16)
- `bac-commentaire-baudelaire-joujou-du-pauvre.html` : copie de 1518 mots (repère : 1 300 au plus)
- `bac-commentaire-desbordes-valmore-ville.html` : copie de 1417 mots (repère : 1 300 au plus)
- `bac-commentaire-gautier-morte-amoureuse.html` : copie de 1369 mots (repère : 1 300 au plus)
- `bac-commentaire-hugo-branche-rude.html` : copie de 1411 mots (repère : 1 300 au plus)
- `bac-commentaire-leconte-de-lisle-hialmar.html` : copie de 1357 mots (repère : 1 300 au plus)
- `bac-commentaire-musset-porte-ouverte-fermee.html` : copie de 1347 mots (repère : 1 300 au plus)
- `bac-commentaire-rousseau-voyager-a-pied.html` : copie de 1367 mots (repère : 1 300 au plus)
- `bac-dissertation-verlaine-metal-vierge-neuf.html` : copie de 1444 mots (repère : 1 300 au plus)
- `bac-dissertation-verlaine-metal-vierge-neuf.html` : sous-partie de 7 phrases (III. Même cette invention sensible n’épu)
- `bac-dissertation-verlaine-metal-vierge-neuf.html` : sous-partie de 7 phrases (sans titre)
- `bac-dissertation-verlaine-souffle.html` : copie de 1545 mots (repère : 1 300 au plus)
- `bac-dissertation-verlaine-souffle.html` : sous-partie de 7 phrases (II. Le souffle ne se mesure pourtant pas)
- `bac-dissertation-verlaine-souffle.html` : sous-partie de 7 phrases (sans titre)
- `bac-dissertation-verlaine-souffle.html` : sous-partie de 7 phrases (sans titre)
- `commentaire-bac-corneille-don-diegue.html` : copie de 1449 mots (repère : 1 300 au plus)
- `commentaire-bac-la-fontaine-animaux-malades.html` : copie de 1485 mots (repère : 1 300 au plus)

### procédés (6)
- `bac-commentaire-ajar-vie-devant-soi.html` : 2 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)
- `bac-commentaire-cioran-spermatozoide.html` : 1 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)
- `bac-commentaire-graffigny-education-femmes.html` : 2 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)
- `bac-commentaire-proust-combray.html` : 1 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)
- `bac-commentaire-rimbaud-les-effares.html` : 1 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)
- `commentaire-bac-la-fontaine-animaux-malades.html` : 1 procédé(s) relié(s) au Petit manuel (repère : 3 au moins)

### redite (2)
- `bac-commentaire-cioran-spermatozoide.html` : citation « à l’état pur » reprise 3 fois
- `bac-commentaire-rimbaud-les-effares.html` : citation « leurs culs en rond » reprise 3 fois
