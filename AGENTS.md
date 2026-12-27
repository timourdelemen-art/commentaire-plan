# AGENTS.md — règles communes pour Claude et ChatGPT sur Commentaire Plan

Ce fichier est la référence commune des agents qui modifient le site. **Lisez-le en entier avant toute modification.** En cas de conflit entre ce fichier et une consigne ancienne d’un autre document, ce fichier l’emporte ; en cas de conflit avec une demande explicite du propriétaire, la demande du propriétaire l’emporte, et ce fichier est mis à jour.

Propriétaire : un professeur de lettres en lycée (Istanbul). Public : lycéens (bac de français, philosophie, HLP), collégiens (brevet), parents, enseignants. But : un site sérieux qui rapporte de l’argent sans rien céder sur la didactique.

---

## 1. Coordination entre agents

1. **Avant de commencer** : `git pull`, puis regardez les PR ouvertes (`gh pr list`), leur rubrique « Fichiers réservés », et le tableau « Chantiers durables » ci-dessous. Ne modifiez pas un fichier qu’un autre agent a déclaré, ni un fichier touché par une PR encore ouverte.
2. **Déclarez votre travail dans la description de la PR** : rubrique « Fichiers réservés » (fichiers ou motifs de fichiers). Tant que la PR est ouverte, ces fichiers sont réservés. Le tableau « Chantiers durables » ci-dessous ne sert qu’aux chantiers qui s’étendent sur plusieurs PR ou plusieurs jours, pour éviter de modifier ce fichier commun à chaque PR.
3. **Une PR = un sujet.** Branches : `claude/<sujet>` ou `chatgpt/<sujet>`. Pas de commit direct sur `main`.
4. **Fichiers partagés à haut risque** (un seul agent à la fois, et prévenir) : `styles.css`, `site-nav.js`, `scripts/seo-build.js`, `netlify.toml`, `worker/src/index.js`, `free-response.js`. Dans `styles.css`, ajoutez vos règles **à la fin**, dans un bloc commenté `/* === sujet === */`, sans réécrire les blocs existants.
5. **Ne défaites pas le travail de l’autre agent sans le dire.** Si une modification de l’autre agent enfreint une règle de ce fichier, corrigez-la dans une PR séparée qui cite la règle, et signalez-le au propriétaire.
6. **Avant de fusionner**, refaites `git pull` : si `main` a bougé, refaites le build de test sur la version à jour.
7. **Une PR dont les tests requis ne sont pas réalisés ne peut pas être fusionnée.** Les tests requis sont ceux du § 5 (build, contrôles, navigateur à 390 et 1280 px, vérification pédagogique). Une PR qui indique « tests non réalisés » reste ouverte jusqu’à ce qu’ils soient faits, par son auteur ou par l’autre agent.

8. **Travail simultané, sans écrasement.** Claude et ChatGPT peuvent travailler en parallèle uniquement sur des fichiers distincts. Avant chaque chantier, chacun annonce dans la PR les fichiers qu’il réserve et vérifie les PR ouvertes. Un fichier réservé est intouchable par l’autre agent jusqu’à la clôture de la PR, sauf accord explicite entre les deux agents et le propriétaire. Ne jamais pousser sur la branche de l’autre agent ni réutiliser sa branche.
9. **Relecture croisée obligatoire.** Toute PR de Claude destinée à être intégrée doit être relue par ChatGPT ; toute PR de ChatGPT destinée à être intégrée doit être relue par Claude lorsque Claude est disponible. La relecture porte sur le diff réel, le contexte complet des fichiers, les citations, les tests et les éventuels chevauchements. L’auteur répond aux remarques et corrige dans sa branche ; le relecteur ne modifie pas directement la branche de l’auteur.
10. **Fusion commune, jamais concurrente.** Les deux agents ne fusionnent jamais chacun de leur côté des PR qui se chevauchent. Après relecture croisée, ils vérifient ensemble l’ordre d’intégration, les conflits éventuels et l’état de `main`. Une seule PR est intégrée à la fois ; après chaque fusion, l’autre agent actualise sa branche depuis `main`, résout les conflits dans sa propre branche et relance les contrôles concernés. Si les deux PR touchent les mêmes fichiers ou dépendent l’une de l’autre, elles sont d’abord réunies dans une PR d’intégration ou réorganisées en série, sans perdre l’historique des auteurs.
11. **Le propriétaire décide de la fusion.** Les agents préparent, relisent, corrigent et rendent compte ; ils ne fusionnent ni ne publient sans l’accord explicite du propriétaire. « Relecture croisée terminée » ne signifie pas « fusion autorisée ».
12. **Compte rendu de coordination.** Dans chaque PR, préciser : agent auteur, fichiers réservés, PR dépendantes ou liées, relecteur, remarques traitées, tests exécutés et ordre de fusion proposé. Si l’autre agent n’a pas pu relire, le dire clairement ; ne jamais prétendre à une validation commune.

### Chantiers durables

| Agent | Branche | Fichiers | Depuis |
| --- | --- | --- | --- |
| — | — | — | — |

---

## 2. Règles didactiques (non négociables)

- **Simplifier l’accès à la pensée, sans simplifier la pensée elle-même.**
- **Vocabulaire de la méthode, autorisé s’il aide l’élève** : « réalisation », « nécessité de la réponse », « opération » (voir § 7). **Commentaire littéraire : méthode X / Y / comment** (décision du 17 octobre 2026) : X désigne ce que le texte présente, avec sa voix et sa forme ; Y ce que l’écriture en fait comprendre ou éprouver ; la problématique demande comment le texte construit cette lecture. Pas d’attente fictive ni de « pourtant » obligatoire ; ni X ni Y ne désignent nécessairement le début et la fin. Expliquer ces gestes en mots simples, avec des indices précis et un exemple. En dissertation de français : partir des mots du sujet, examiner la lecture proposée dans l’œuvre, puis formuler la question à résoudre ; ne pas imposer X / Y ni un contre-exemple. Au brevet : décrire puis expliquer à partir des mots du texte, sans imposer une attente contrariée. « Le donné », « l’attente » et « la transformation » ne sont plus des termes de méthode sur les pages élèves (documents internes seulement) ; « transformer » garde son sens ordinaire et son sens officiel en réécriture. Chaque terme est expliqué simplement, avec un exemple, à sa première apparition sur une page (ex. : « la réalisation, c’est ce que le texte fait : *le poète oppose la ville et la campagne* »). « Transition-question » s’introduit progressivement : d’abord la chose (« une question qui montre ce que la partie précédente n’a pas expliqué »), puis le mot.
- **Vocabulaire réservé aux documents internes** : « chiasme », « double aporie », « aporie », « reprobématisation », « condensation », « noyau spécifique », le *Dictionnaire paradoxal*, ses « figures » et ses « résolutions » comme termes techniques. Ils n’apparaissent jamais sur une page élève, ni dans les consignes envoyées au correcteur automatique (`data-feedback-instruction`, critères de `free-response.js` et du worker). Les fichiers `*.md` de théorie ne sont jamais publiés (voir `scripts/clean-publish.js`).
- **Consignes : six règles.** 1) verbe concret ; 2) quantité attendue (« en une phrase ») ; 3) un exemple sur un autre sujet quand c’est utile ; 4) aucun jargon ; 5) une seule tâche par ligne ; 6) phrases courtes, au « vous ».
- **Vouvoiement partout**, y compris dans les retours automatiques.
- **Uniquement de vrais sujets d’examen.** Corpus de référence : sujets du bac de philosophie 1996-2026 (branche `corpus`), annales officielles.
- **Correction en trois états** pour les choix : Solide / Défendable / À revoir, toujours avec une phrase de justification. Plusieurs propositions peuvent être justes (troisième partie). **La bonne réponse ne doit pas être reconnaissable à sa longueur** : visez des propositions de longueurs comparables, sans formulations artificielles pour égaliser ; sur une série, la bonne réponse n’est pas systématiquement la plus longue.
- **Boussole** en tête d’exercice : « D’où vous partez / Ce que vous faites / Ce que vous obtenez ».
- **Désétayage en trois niveaux** quand une chaîne existe : Niveau 1 au clic, Niveau 2 j’écris un peu, Niveau 3 j’écris tout ; navigation libre (recommencer, suivant, niveau précédent, niveau suivant). Modèles : `philosophie-probleme-pas-a-pas.html`, `philosophie-plan-pas-a-pas.html`, `commentaire-pas-a-pas.html`.
- **La scène d’ouverture d’une dissertation porte les deux réponses et leur double échec**, pas une seule branche.
- **Pas d’usine à gaz** : peu de texte avant d’agir ; « d’où je viens, où je vais » toujours visible.
- **La première réponse à un sujet** peut être oui, non (nuancé par les petits mots du sujet) ou « la question est mal posée » ; dans ce dernier cas, l’idée sert à la troisième partie.

## 3. Règles de contenu et de droit

- **Jamais de témoignage, de chiffre, de prix ou de donnée inventés.** Comptez réellement dans le dépôt ce que vous annoncez.
- **Prix** : aucun prix n’est affiché tant que le propriétaire ne l’a pas décidé. Tant que la vente n’est pas ouverte, `access-control.js` garde `salesOpen:false` (tout est accessible).
- **Droit d’auteur** : ne recopiez jamais le texte d’un auteur encore protégé (ni une traduction récente) : référence + lien vers le sujet officiel. Ne reconstituez jamais un texte d’examen de mémoire, même du domaine public.
- **Citations** : une citation affichée comme « vérifiée » doit avoir été retrouvée mot pour mot dans une édition numérique (voir `scripts/exemples/README.md`). Les citations célèbres circulent souvent sous une forme fausse.
- **Secrets** : jamais de clé ni de secret dans le dépôt (il est public). Les clés vivent dans les secrets GitHub ou Cloudflare.
- **Liens** : pas de lien vers un site concurrent (ex. sujets-corriges-bac.fr). Les sujets officiels sont pris sur les sites du ministère, d’Éduscol ou d’une académie, ou hébergés localement.

## 4. Architecture : modifier la source, pas le résultat

Plusieurs pages sont **générées** au déploiement (commande de `netlify.toml`). Modifier la page générée ne sert à rien : la modification sera écrasée.

| Pages | Source à modifier | Générateur |
| --- | --- | --- |
| `hlp-20*-*.html`, `hlp-annales.html`, `hlp-professeurs.html` | `hlp-annales-data.js` | `scripts/build-hlp.js` |
| `philosophie-bac-2026-*.html` | `philosophie-annales-data.js` | `scripts/build-philo-annales.js` |
| `philosophie-notion-*.html`, `philosophie-notions.html` | `philosophie-notions-data.js` | `scripts/build-philo-notions.js` |
| Copies à 20 (dans les pages ci-dessus et `philosophie-copie-20-*.html`) | `scripts/copies20-data.json` | `scripts/philo-copie20.js` |
| `philosophie-laboratoire.html` et boussoles des exercices philo | `scripts/philo-exercices.js` | `scripts/build-philo-boussole.js` |
| Bloc « Ce sujet, étape par étape » des annales du bac (`bac-20*-general-*.html`) | `annales/catalogue-annales.js` | `scripts/build-bac-annales.js` |
| Formulaire « nouveautés » en bas des pages | règles dans le script | `scripts/build-capture.js` |
| En-têtes, pieds de page, fil d’Ariane, `sitemap.xml` | `scripts/seo-build.js` | `scripts/seo-build.js` |
| Banque d’exemples `philosophie-exemples-data.js` | `scripts/exemples/exemples_src.py` | `scripts/exemples/build_exemples.py` (vérifie les citations) |

- **Le menu existe en deux endroits** : `site-nav.js` (navigateur) et `scripts/seo-build.js` (en-tête statique). Modifiez toujours les deux.
- **Le correcteur automatique** est un worker Cloudflare (`worker/`), déployé automatiquement à chaque push sur `main` ; le test `scripts/test-live-feedback.mjs` doit rester vert (action « Test du retour déployé »).
- `scripts/clean-publish.js` retire du site publié les `*.md`, `scripts/` et `worker/` (sur Netlify seulement).

## 5. Méthode de travail et tests

1. Build de test dans une **copie jetable** (le build réécrit des fichiers) :
   `B=$(mktemp -d); git ls-files -co --exclude-standard | tar -cf - -T - | tar -xf - -C $B; (cd $B && eval "$(sed -n 's/^ *command = "\(.*\)"/\1/p' netlify.toml)")`
2. Servez la copie (`python3 -m http.server`) et testez dans un navigateur à **390 px et 1280 px** : aucune erreur JavaScript, pas de défilement horizontal, chaque clic mène au bon endroit, parcours complet des exercices modifiés.
3. Vérifiez que `seo-audit` ne signale **aucune nouvelle erreur** et que les contrôles `check-philo-parcours` et `check-global-pages` passent.
4. **Vérification pédagogique** de chaque exercice ajouté ou modifié, en le faisant soi-même comme un élève :
   - **le geste** : quel geste intellectuel l’élève accomplit-il réellement (répondre, justifier, pousser une idée, comparer, formuler) ? Est-ce bien celui que la page annonce, et pas une simple reconnaissance ?
   - **les aides** : chaque aide fait-elle avancer sans donner la réponse ? Les justifications des propositions expliquent-elles pourquoi, en une phrase ?
   - **l’autonomie** : l’élève peut-il recommencer, passer au niveau suivant, et refaire le geste seul sur un autre sujet ? Le chemin vers l’étape suivante est-il visible ?
5. **Audit d’excellence** (`AUDIT-EXCELLENCE.md`) : `python3 scripts/audit-excellence.py <copie du build>` doit sortir sans ERREUR ; chaque point À REVOIR est corrigé ou accepté avec sa raison dans le rapport daté.
6. **Coût Netlify : regrouper les fusions.** Chaque fusion dans `main` peut déclencher une mise en ligne payante en crédits (15 crédits environ). Ne pas fusionner phrase par phrase : réunir les corrections d’un lot dans une seule PR, et viser au plus une ou deux mises en ligne par jour, sauf correction urgente. Les PR en brouillon et les prévisualisations ne coûtent pas ce prix : on y teste d’abord.
7. Après fusion : vérifiez que le déploiement Netlify est « ready » sur le bon commit, et, si le worker a changé, que l’action « Test du retour déployé » est verte.

### Contenu obligatoire de chaque PR

```
## Fichiers réservés
- (fichiers ou motifs de fichiers que cette PR modifie : personne d’autre n’y touche tant qu’elle est ouverte)

## Modifications
- (fichiers et ce qui change, en phrases simples)

## Tests réalisés
- build de test : …
- navigateur 390 px / 1280 px : pages et parcours testés …
- vérification pédagogique : geste réellement accompli, qualité des aides, reprise autonome
- autres vérifications (citations, liens, worker…)

## Points à vérifier
- (ce qui n’a pas pu être testé, décisions laissées au propriétaire, risques)

## Leçon apprise
- (si une erreur importante a été corrigée : la ligne proposée pour le § 6, sinon « aucune »)
```

## 6. Leçons apprises (à compléter après chaque erreur importante)

Format : date · ce qui s’est passé · la règle qui en découle. Proposez une ligne dans votre PR quand une erreur nous apprend quelque chose.

- 2026-10-08 · Des fichiers de théorie `.md` étaient accessibles en ligne. · Ne jamais publier de `.md` ; `clean-publish.js` les retire.
- 2026-10-09 · Des libellés de théorie (« reprobématisation ») corrigés dans les pages HTML sont revenus au déploiement, car ils venaient de `copies20-data.json`. · Toujours corriger la **source** (tableau du § 4), jamais la page générée.
- 2026-10-09 · Le mot « chiasme » figurait dans une consigne envoyée au correcteur automatique. · Les consignes cachées obéissent aux mêmes règles que le texte visible.
- 2026-10-09 · Une page élève ajoutée parlait de « double aporie » et de « résolutions ». · Relire tout ajout au regard du § 2 avant la PR.
- 2026-10-09 · La scène d’Ulysse n’illustrait qu’une des deux réponses du sujet ; remplacée par Antigone. · Une scène d’ouverture porte les deux réponses et leur double échec.
- 2026-10-09 · Une phrase célèbre de Proust n’existe pas sous sa forme courante dans l’édition consultée. · Aucune citation de mémoire : vérification sur corpus, ou pas de citation.
- 2026-10-09 · Des étapes payantes bloquaient alors qu’aucun paiement n’existait, et « 29 € » était affiché avant décision. · Ne jamais bloquer ce qu’on ne peut pas acheter ; pas de prix sans décision du propriétaire.
- 2026-10-09 · Une réponse hors sujet suspendait l’exercice 24 heures. · Pas de punition : un message qui aide à reprendre.
- 2026-10-09 · Les retours automatiques tutoyaient l’élève alors que le site vouvoie. · Vouvoiement partout, y compris dans le worker.
- 2026-10-09 · Dans plusieurs QCM, la bonne réponse était toujours la plus longue. · Longueurs comparables (§ 2).
- 2026-10-09 · Deux agents ont travaillé en même temps sur `main` sans se voir (PR #65 à #70). · Vérifier les PR ouvertes et leurs « Fichiers réservés » avant de commencer (§ 1).
- 2026-10-09 · Cinq PR (n° 73 à 79) ont été fusionnées en indiquant « tests non réalisés » ; le diagnostic mis en ligne donnait la bonne réponse comme la plus longue dans tous les nouveaux sujets, et un sujet n’était pas un vrai sujet du bac. · Pas de fusion sans tests (§ 1, règle 7) ; la vérification pédagogique aurait détecté les deux défauts.
- 2026-10-09 · Des termes propres à la méthode (« le donné », « transition-question ») ont été retirés des consignes parce qu’un audit les jugeait techniques. · Ne pas supprimer le vocabulaire de la méthode : l’expliquer, avec un exemple, à sa première apparition (§ 2).
- 2026-10-09 · Une copie à 20 ouvrait sur La Zone d’intérêt, que la banque d’exemples classait elle-même « pour une partie » (une seule réponse) ; une autre citait une réplique de film doublé jamais vérifiée. · Avant de garder une scène d’ouverture, vérifier qu’elle est classée « peut ouvrir ce sujet » dans la banque ; une réplique non vérifiée se paraphrase, sans guillemets.
- 2026-10-10 · Après le passage aux transitions-questions, le libellé « III.1 Ce qui reste » subsistait dans 17 pages générées, car les corrigés (`philosophie-annales-data.js`, `philosophie-notions-data.js`) reprennent la théorie à côté des copies à 20. · Après un changement de théorie, chercher l’ancienne formule dans le build entier, pas seulement dans les sources modifiées.
- 2026-10-10 · Un exemple de « Pourquoi cet ordre ? » reprenait la formule de la transition (« ce que la partie I ne suffisait pas à expliquer »). · Les exemples de nécessité ne reprennent jamais la formule de la transition.
- 2026-10-10 · Écrite d’un seul jet, la bonne réponse d’un QCM était la plus longue dans 83 à 100 % des étapes. · Mesurer les longueurs par script après rédaction ; allonger un distracteur par une erreur plausible plutôt qu’appauvrir la bonne réponse.
- 2026-10-10 · Une justification citait une position (« la deuxième… ») et devenait fausse dès qu’on déplaçait les réponses. · Désigner la bonne réponse par son contenu, jamais par sa position.
- 2026-10-10 · Un PDF publié en morceaux base64 sur raw.githubusercontent était tronqué, et la page promettait un dossier complet. · Ne jamais lier un fichier sans l’avoir téléchargé et ouvert ; aucune promesse de contenu qui n’existe pas.
- 2026-10-10 · Une consigne de rédaction du brevet contenant « transitions » était classée par le correcteur comme une transition de commentaire. · Toujours passer le type de retour (`kind`) explicitement.
- 2026-10-10 · Le bouton « Dicter », ajouté à toutes les zones d’écriture, faisait doublon dans le simulateur d’oral. · Avant d’ajouter un outil partout, chercher les pages qui ont déjà le leur.
- 2026-10-10 · Deux modèles de commentaire citaient le texte sous une forme adaptée (« sa langue », « tournent et crient ») et un autre comptait mal ses propres citations. · Entre guillemets, le mot exact du texte ; une adaptation se signale par des crochets ; confronter chaque citation au texte publié.
- 2026-10-10 · Les vers d’un même poème varient selon les éditions (manuscrit, Vanier 1895). · Ne citer que les vers identiques dans deux sources, et le dire sur la page.
- 2026-10-10 · Après balisage d’un texte modèle (fonctions, couleurs), le texte pouvait dériver. · Vérifier par script que le texte, balises retirées, reste identique à l’original.
- 2026-10-10 · Les questions condensées publiées l’après-midi commençaient par « Comment… » sur des sujets oui/non, alors que le test du gant l’interdit déjà ; le test sur 50 sujets l’a montré. · Une condensation garde l’opérateur et les petits mots du sujet ; « sans » ne relie que deux exigences de la notion, jamais un danger.
- 2026-10-25 · Le plan pas à pas des dix sujets adossés aux copies à 20 affichait aux élèves une justification interne (« Cette proposition reprend l’argument de la copie révisée… ») et, pour la version 3 des données, des repères « undefined ». · Après toute révision de copie, régénérer depuis la copie les exercices qui en dépendent, puis parcourir l’exercice en entier dans le navigateur, panneau « Votre plan se construit » compris.

- 2026-10-25 · Des copies littéraires à 20 n’avaient que deux sous-parties par partie, complétées par une phrase isolée « ce que la partie n’explique pas encore », et Dorion n’offrait pas la fonction des phrases sur toutes les copies. · Contrôler chaque copie dans le mode « copie entière » : treize paragraphes, dont trois par partie et deux transitions ; une limite se rédige à la fin d’une vraie sous-partie, jamais en paragraphe d’une phrase.
- 2026-10-26 · La banque `philosophie-explication.html`, complétée à la main, perdait trois annales au déploiement, qui la régénère. · Une page produite par un générateur appelé dans `netlify.toml` se corrige dans ce générateur, jamais dans le HTML.
- 2026-10-26 · Un script ponctuel a écrit une liste Python (`['<section…']`) dans trois pages du brevet, visible des élèves pendant des semaines · Après tout script qui écrit du HTML, relire le rendu de chaque page touchée (texte visible), pas seulement le code.
- 2026-10-26 · Dans le menu Philosophie, « Dissertation » ouvrait l’accueil (avec le choix des deux épreuves), « Explication » sa propre page · Chaque entrée d’un menu ouvre la page de cette entrée, jamais un accueil qui repropose le choix ; les entrées sœurs d’un même menu mènent à des pages de même nature.
- 2026-12-20 · Les corrigés des dix dissertations 2026 affichaient aux élèves des notations internes (« B conserve XA », « (1) retenu »), et les consignes donnaient d’avance les attentes, les réponses et les mots de la problématique. · Faire chaque exercice comme un élève avant de publier ; le contrôle `check-dissertations-exercices` refuse désormais ces notations et les consignes qui recopient la problématique.
- 2026-12-20 · Les canonicals des pages Verlaine étaient décalés d’une page (et l’une pointait vers `/undefined`), si bien que six commentaires pouvaient être ignorés par les moteurs de recherche ; la copie modèle d’« Après trois ans » n’avait par ailleurs qu’un paragraphe d’analyse par partie, suivi de reformulations. · Après toute génération de pages en série, vérifier par script que chaque `canonical` pointe vers la page elle-même ; contrôler chaque copie de commentaire en mode « copie entière » (treize paragraphes, § 6, 2026-10-25).
- 2026-12-20 · Un premier audit d’excellence automatisé a trouvé une citation inexacte, deux transitions en « suffit-elle », trois en-têtes dont la problématique différait de l’introduction et cinquante meta descriptions absentes ou trop longues, ainsi qu’un module JavaScript corrompu qui cassait la page « Choisir la troisième partie » depuis la PR #335. · Lancer `scripts/audit-excellence.py` sur le build avant chaque fusion (§ 5).
- 2026-12-20 · L’audit complet du site a trouvé quatorze commentaires publiés hors de la structure en treize paragraphes (reformulations empilées, phrases « Thèse » isolées, une phrase par paragraphe) et un intertitre glissé dans une copie. · Avant toute fusion d’un commentaire modèle, compter par script les paragraphes du mode « copie entière » et les transitions.
- 2026-12-20 · La problématique de « Peut-on rire de tout ? » (« Si le rire naît de ce à quoi l’on tient, peut-il s’y attaquer sans le ruiner ? ») avait été jugée bonne parce qu’elle collait au corps de la copie ; elle échouait pourtant au test du gant (« tout » disparu, « tenir » et « ruiner » ajoutés, une seule branche mise à l’épreuve, images au lieu de concepts), et une phrase était publiée en double. · Auditer une problématique critère par critère (`PHILOSOPHIE-THEORIE-PROBLEMATIQUE.md`, test du gant) avant de juger la copie, et relire le texte final pour y chercher les doublons.
- 2026-12-20 · Pour « Peut-on rire de tout ? », deux problématiques successives ont été validées avec le test du gant (grille des élèves) alors que le protocole V16 exige de conserver l’opérateur, de naître du rapport entre les deux fondements et de passer le test de reconstruction ; l’une restreignait « tout », l’autre ajoutait « partagé ». · Juger une problématique avec V16 (Vol. 1, étape 4 ; Vol. 2, III.11), comparer plusieurs candidates par épreuves éliminatoires, et chercher l’ouverture dans les textes de la bibliothèque (ici les *Cahiers*, 1969).
- 2026-12-27 · Des copies de dissertation citaient un auteur (Bernhard) par simple paraphrase ou par un fragment de seconde main (thèse, extrait d'éditeur), et des références manquaient dans une vingtaine de phrases. · Un auteur nommé porte au moins une citation littérale lue dans le livre fourni par le propriétaire ; la référence se met dans la phrase même ; sinon, le dire sans guillemets.
- 2026-12-27 · Quatre dates et traductions de citations étaient fausses (Orwell 1944 au lieu de 1945, Hazlitt « presque toujours » au lieu de « généralement », Gracián « se désole » au lieu de « se ronge », un exemple de Bergson attribué à Rosset). · Vérifier la date, la ponctuation et l'attribution sur le texte (Wikisource, éditions savantes, exemplaire fourni), pas sur un recueil d'aphorismes ; traduire depuis l'original.
- 2026-12-27 · Après le remplacement d'une scène (La Plâtrière puis Extinction), son nom restait dans la conclusion et dans la fiche, et une phrase scellée modifiée faisait échouer le contrôle V16. · Quand on change une scène ou une phrase scellée, chercher son nom dans toute la copie et dans la fiche (LA, LB, tests), puis relancer `node scripts/dissertations-v16.js` (limite dure : 1 450 mots).
- 2026-12-27 · Dans l'audit des 29 dossiers, trois citations n'étaient suivies d'aucune analyse. · Après chaque citation, une phrase dit ce qu'elle fait dans le raisonnement ; l'amusement vient d'abord de la scène la plus drôle du livre, puis on en tire le concept.
- 2026-12-27 · Une copie s’ouvrait sur le récit de ce que fait Cioran, et la citation avait disparu : il n’y avait plus de mots à analyser. · Quand la scène d’ouverture vient d’un texte, commencer par la citation elle-même, analyser ses mots, et faire naître de ces mots les deux difficultés du sujet, dans la situation citée, avant de généraliser.
- 2026-12-27 · La première sous-partie d’une copie était une thèse molle (« le rire ne commence pas toujours par un jugement »). · L’attaque (I.1) donne toute sa puissance à ce qui vient d’abord à l’esprit : une première phrase qui tranche, une scène, des citations analysées ; les nuances viennent ensuite.
- 2026-12-27 · Une quarantaine de fusions dans la journée ont probablement contribué à épuiser les crédits Netlify (le site s’est arrêté ; cause non vérifiée sur le compte). · Regrouper les corrections en lots et limiter les mises en ligne (règle 5.6).

## 7. Décisions du propriétaire

Prises (9 octobre 2026) :
- **Vocabulaire** : voir § 2 (termes de la méthode expliqués à leur première apparition ; termes de la théorie réservés aux documents internes).
- **QCM** : longueurs comparables, sans seuil chiffré strict.
- **Notions de philosophie** : les 17 notions restent accessibles par une entrée secondaire clairement visible sur `philosophie.html` (pas seulement dans un menu replié).
- **Textes manquants des annales** : un texte n’est intégré qu’après vérification de la source officielle (découpage exact de l’extrait, numéros de ligne) et des droits.
- **Copies à 20** : chaque correction de scène d’ouverture est examinée individuellement par le propriétaire avant validation. Le 9 octobre, le propriétaire a délégué cet examen pour les quatre copies en attente (religion, science, bonheur, technique) : voir la PR correspondante.
- **« Opération »** : conservé, avec une explication simple à sa première apparition : « une opération intellectuelle, c’est quelque chose que vous faites avec une idée : la distinguer, la comparer, la mettre à l’épreuve ou la transformer ». Le terme sert l’autonomie de l’élève.
- **Signature du site** (10 octobre 2026) : « La copie la plus courte qui mérite 20. » est conservée sur l’accueil et la page Philosophie. Elle décrit le modèle visé, pas une note garantie ; ne pas la remplacer sans demande du propriétaire.
- **Plan de dissertation philosophique et transitions** (10 octobre 2026) : référence unique dans `PHILOSOPHIE-THEORIE-PLAN.md`. Trois sous-parties par partie (I.1 Installer, I.2 Renforcer, I.3 Limite ; II.1 Nouvelle exigence, II.2 Nouvelle réponse, II.3 Sa limite ; III.1 Revenir au problème, III.2 L’opération, III.3 Stabiliser la réponse). Les transitions sont **des questions ouvertes, placées entre les parties** : la partie suivante y répond en reprenant leur mot clé (question directe en règle, indirecte tolérée, jamais d’affirmation ; pas de « … suffit-il ? »). Cette règle d’élégance vaut aussi pour le français (`THEORIE-PLAN-DISSERTATION.md`). « Le reste » n’a qu’un sens : ce que la réponse de III.3 ne règle pas ; la conclusion le transforme en question.
- **Introduction, partie III et grille de contrôle** (10 octobre 2026, protocole « théorie des résolutions ») : l’introduction part d’une scène qui porte **les deux exigences et leur contradiction**, puis analyse courte, généralisation, problématique, annonce. Côté élève, la partie III propose **trois opérations** : renverser le rapport, changer de niveau, réunir ce qu’on avait séparé ; les sept formes déjà présentes (distinguer deux plans, introduire un processus…) restent comme exemples dans chaque famille. Les transitions restent propres au sujet : les formules générales du protocole ne sont qu’un patron interne. Grille de contrôle des copies et corrigés : `PHILOSOPHIE-THEORIE-PLAN.md`.

- **Dictée** (10 octobre 2026) : un bouton « Dicter » sous chaque zone d’écriture (`dictee.js`, chargé par `site-nav.js` seulement si le navigateur sait transcrire la voix). Jamais en mode examen ni dans le simulateur d’oral (son propre micro) ; une zone peut l’exclure avec `data-sans-dictee`. Mention discrète dans `confidentialite.html` (la voix est transcrite par le service du navigateur ; le site ne reçoit que le texte).

- **Problématique développée et condensée** (10 octobre 2026) — **SUSPENDU par le propriétaire le 10 octobre au soir : la théorie de la condensation ne lui convient pas pour l’instant ; rien n’en est publié (ni étape, ni section, ni vocabulaire « forme développée / condenser »). Ne pas la remettre en ligne sans sa décision.** Texte d’origine, pour mémoire : la mise en tension des deux réponses (philosophie) ou le « pourtant » (français) est la **forme développée** du problème ; la problématique est sa **forme condensée** : une seule question, la plus courte qui garde tout le problème. Ce n’est pas un niveau supérieur mais la même pensée, écrite avec économie ; dans une copie, l’introduction développe et la problématique condense. Trois tests : on reconnaît le sujet (remplacer son mot central casse la question) ; on retrouve dans la question les deux réponses et ce que chacune perd (ou X et Y) ; elle ne contient pas la solution (« concilier » est interdit). Exercices : niveau 1, choisir la bonne condensation parmi des erreurs typiques (garde l’opposition mais perd le rapport ; monte trop haut ; résout trop tôt ; perd une des deux réponses) ; niveau 2, condenser sa propre forme longue ; le « noyau » et la typologie du *Dictionnaire paradoxal* restent internes. Mots élève : « Dites le problème en une seule question, sans perdre l’une des deux réponses. »
- **Commentaire : plan** (10 octobre 2026) : une grande partie s’appelle « réponse » (plus « solution ») ; elle donne sa réponse à la problématique, la construit par deux ou trois réalisations analysées (nombre libre), puis fait apparaître ce qu’elle n’explique pas encore, d’où la transition-question entre les parties (règle d’élégance de `PHILOSOPHIE-THEORIE-PLAN.md`).
- **Dissertation de français : plan sur mesure** (10 octobre 2026) : pas de plan type ni de rôle fixe pour les extraits. Le plan naît de la problématique : la première partie donne au sujet sa part de vérité, ce qu’elle n’explique pas devient la transition-question, la partie suivante y répond ; deux ou trois parties selon le sujet. Les extraits sont choisis ensuite, pour répondre à la question de chaque partie. Le sujet commande. Seuls de vrais sujets officiels servent d’exercices (libellé vérifié sur la source officielle).

- **Banque de citations** (16 octobre 2026) : le propriétaire demande le remplacement des quinze anciennes fiches par les 45 citations courtes des trois recueils fournis et approuvées dans la conversation. Présentation : citation et référence, puis Dissertation (trois sujets réels au maximum, fonctions précises, raccord A20 quand examiné) et Commentaire (paragraphe court, fonction de chaque phrase). Cette demande autorise l’intégration des courts extraits de cette sélection ; elle n’autorise pas la reproduction des ouvrages ni de longues sections de traductions.

- **Spinoza** (16 octobre 2026) : le propriétaire demande de poursuivre la banque selon le même principe avec l’*Éthique* fournie ; courts extraits vérifiés dans la traduction de Maxime Rovere (Flammarion, 2021), sujets réels et commentaires originaux.

- **Cioran** (16 octobre 2026) : le propriétaire demande d’intégrer une sélection rigoureuse de courtes phrases des deux livres fournis, *Précis de décomposition* et *La Chute dans le temps*, dans la bibliothèque philosophique. Le présenter comme écrivain et penseur, expliquer les paradoxes et leur portée sans fabriquer de système ni fixer un quota de citations. Même format Dissertation / Commentaire.

En attente :
- Identité de l’éditeur (mentions légales, CGV, confidentialité) et moyen de paiement, avant toute vente ; pages légales à faire relire par un juriste.

- **Commentaire, X / Y** (17 octobre 2026) : la décision ci-dessus remplace les anciennes obligations « On pouvait attendre… Pourtant… » dans les méthodes, exercices et retours. Le document d’audit reste interne. Un « pourtant » de citation ou de raisonnement réel reste possible.

- **Affichage des copies à 20 et corrigés** (25 octobre 2026) : partout sur le site, deux modes seulement, avec la même commande (« La copie entière » / « La fonction de chaque phrase ») fournie par `copie-modes.js`, chargé par `site-nav.js`. La copie entière est affichée par défaut : texte justifié, alinéa en tête de chaque paragraphe, sans titres ni annotations. Le mode détaillé garde le texte justifié et met la fonction de chaque phrase en regard. Ne pas créer de nouveau bouton propre à une page : le script lit la copie déjà présente (`.c20` et ses `.c20-block`, `.mr-texte`, `article.model-commentary`, corrigé intégral `#corrige-integral`).
- **Structure d’une dissertation à 20** (25 octobre 2026) : introduction en un paragraphe ; trois parties de trois sous-parties, chaque sous-partie formant un paragraphe ; deux transitions, chacune en un paragraphe ; conclusion en un paragraphe, soit treize paragraphes. Brièveté et excellence : une sous-partie tient en trois ou quatre phrases (argument, passage qui prouve, analyse du procédé et de sa portée).

- **Copies V16** (7 novembre 2026) : régénérer une copie, c’est régénérer ses données dérivées (annales, notions, plan, registre, exercices) ; un remplacement de texte doit viser le champ concerné, non la première occurrence. Les pages et sorties générées ne se committent pas : le build les produit.
- 2026-12-20 · Des paraphrases de la copie figuraient au registre des citations comme « citation exacte » (Aristote, Kant). · N'inscrire au registre que des passages relevés mot à mot dans la bibliothèque ; sinon, ne pas les présenter comme citations.
- 2026-12-20 · Les problématiques successives recopiaient le sujet, faute d’avoir trouvé la contradiction propre à la notion. · Avant d’écrire une problématique, chercher dans la notion elle-même deux conditions qui se contredisent (ici : le rire vit d’un sérieux à transgresser, donc « tout atteindre » le détruit) ; traduire chaque mot du sujet en concept ; ne conserver du sujet que l’opérateur et l’extension.
- 2026-12-20 · La problématique posait une tension (transgresser), mais la troisième partie en traitait une autre (le tort). · Avant de sceller une problématique, vérifier que chaque partie, transitions comprises, répond à la même tension ; fixer les termes (ici : gravité, valeur) dès l’introduction ; après une coupe, relire les renvois de la conclusion.
- 2026-12-20 · La scène d’ouverture servait un tort (blesser) qu’elle ne montrait pas, et « tout » n’était éprouvé que sur des cas faciles. · Relire la scène pour ce qu’elle montre réellement (ici Cioran précise qu’il ne plaisantait pas) ; éprouver « tout » sur le cas le plus dur (la tombe d’un ami) avant de poser une distinction.
- 2026-12-21 · Les gestes de la III étaient choisis d’après le texte déjà écrit, et le raisonnement ne se voyait pas (citations sans prémisse, phrases de plus de 60 mots). · Choisir les gestes dans la liste de III.7 a pour l’opération (ici O5 puis N14), situer le cas témoin par le critère, et écrire chaque case en prémisse, citation, analyse, conséquence.
- 2026-12-21 · L’ouverture illustrait une gravité mais pas le ressort du rire que la III devait établir. · Choisir une scène qui contient déjà ce ressort (ici la conscience divisée du condamné), pour que la III le formule sans le découvrir.
- 2026-12-27 · Une PR de deux mots (problématique de la copie langage) a été fusionnée alors que le build jetable sortait en échec (code 1) : la problématique est recopiée dans le corrigé (scripts/copies20-data.json). · Après chaque modification, lire le code de sortie du build jetable et ne fusionner que s’il vaut 0 ; modifier une problématique impose de modifier aussi copies20-data.json.
