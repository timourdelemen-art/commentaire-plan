# Protocole d’audit d’excellence

Document interne (non publié). Il complète `AGENTS.md` : avant toute fusion qui touche une page élève, et une fois par mois sur le site entier, on applique ce protocole.

**Ce que vise le site** : « la copie la plus courte qui mérite 20 ». Une page excellente est **juste** (rien d’inexact), **nécessaire** (chaque phrase a une fonction, aucune redite), **lisible** (structure visible, consignes simples, vouvoiement) et **trouvable** (référencement propre).

## 1. Comment l’appliquer

1. Build de test dans une copie jetable (`AGENTS.md`, § 5).
2. Contrôle automatique :
   `python3 scripts/audit-excellence.py DOSSIER_DU_BUILD --rapport rapport.md`
   Le script sort en erreur s’il reste une **ERREUR**. Les points **À REVOIR** s’examinent un par un.
3. Contrôle navigateur à 390 et 1280 px des pages touchées : aucune erreur JavaScript, aucun défilement horizontal, les deux modes d’affichage des copies fonctionnent.
4. Lecture d’excellence (§ 3) des copies et exercices modifiés, faite comme un élève.
5. Chaque point À REVOIR est soit corrigé, soit accepté avec sa raison dans le rapport daté (`AUDIT-EXCELLENCE-RAPPORT-AAAA-MM-JJ.md`). Une ERREUR acceptée pour une raison durable s’inscrit dans la liste `EXCEPTIONS` du script, avec cette raison.

## 2. Critères contrôlés par le script

| Famille | Critère | Niveau |
| --- | --- | --- |
| Technique | `canonical` présent et pointant vers la page elle-même (pages indexables) | ERREUR |
| Technique | `title` présent et unique, `h1` présent | ERREUR |
| Technique | meta description présente ; 70 à 170 caractères | ERREUR / À REVOIR |
| Technique | chaque script publié (`*.js`) a une syntaxe valide, comme script classique ou comme module | ERREUR |
| Langue | aucun reste technique visible (`undefined`, `NaN`, `[object`, listes Python, accolades de gabarit) | ERREUR |
| Langue | aucun terme de théorie interne visible (aporie, reproblématisation, noyau spécifique, *Dictionnaire paradoxal*, condensation) | ERREUR |
| Langue | consignes au vouvoiement (étiquettes, aides de saisie, consignes du correcteur), citations et répliques exclues | ERREUR |
| Copie modèle | 13 paragraphes dont 2 transitions (introduction, 3 × 3 sous-parties, conclusion) | ERREUR |
| Copie modèle | transitions en questions, jamais en « … suffit-il ? » | ERREUR |
| Copie modèle | aucun paragraphe d’une seule phrase hors transitions | ERREUR |
| Copie modèle | aucune fonction de phrase avec un terme de méthode retiré (« le donné », « transformation », « THÈSE ») | ERREUR |
| Copie modèle | chaque citation entre guillemets se retrouve mot pour mot dans le texte publié sur la page | ERREUR |
| Copie modèle | problématique de l’en-tête identique à celle de l’introduction | ERREUR |
| Brièveté | copie de 1 300 mots au plus ; sous-partie de 6 phrases au plus ; phrase de 50 mots au plus, citations exclues | À REVOIR |
| Redite | une même citation (hors titre) reprise plus de deux fois | À REVOIR |
| Procédés | au moins trois procédés reliés au *Petit manuel des procédés* (`data-m`) dans un commentaire | À REVOIR |

## 3. Lecture d’excellence (non automatisable)

Pour chaque copie modèle, répondre oui à chaque question ; sinon corriger.

1. **Problématique** : dit-elle ce que le texte présente et ce qu’il fait éprouver, et demande-t-elle comment il construit cette lecture ? Est-elle propre à ce texte (impossible à recopier sur un autre) ?
2. **Réponses** : la première phrase de chaque partie répond-elle à la problématique ? Les parties II et III reprennent-elles le mot clé de la transition qui les précède ?
3. **Sous-parties** : chacune avance-t-elle d’une idée (réalisation, passage exact, procédé, effet ici, gain), sans reformuler la précédente ?
4. **Limite** : la fin de I.3 et de II.3 fait-elle apparaître ce que la réponse n’explique pas encore, sans recopier la transition ?
5. **Citations** : courtes, exactes, intégrées à la phrase, jamais décoratives ?
6. **Procédés** : chaque procédé nommé est-il suivi de son effet ici, dans ce passage ?
7. **Conclusion** : répond-elle, donne-t-elle la portée, et l’ouverture est-elle une question née de ce qui reste en suspens ?
8. **Brièveté** : peut-on retirer une phrase sans rien perdre ? Si oui, la retirer.

Pour chaque exercice : la consigne a un verbe concret, une quantité, une seule tâche ; elle ne donne pas la réponse ; la correction proposée coïncide avec le modèle publié ; l’élève peut recommencer et voit l’étape suivante.

## 4. Ce que le protocole ne remplace pas

Les contrôles existants du build (`check-global-pages`, `check-philo-parcours`, `check-dissertations-exercices`, `seo-audit`, `performance-budget`) et les contrôles navigateur de `scripts/check-browser-*.cjs` restent obligatoires. Les formats propres (rédactions du brevet, essais HLP, explications de philosophie) suivent leurs contrôles dédiés ; le script ne leur applique que les critères techniques et de langue.
