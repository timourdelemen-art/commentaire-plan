# Audit des citations et des opérations dans les dissertations publiées

Date : 26 décembre 2026  
Branche : `chatgpt/audit-exhaustif-citations-operations-20261226`  
État : première passe structurelle ; audit de fond non terminé ; aucune copie modifiée.

## Objet

Vérifier, pour chaque sous-partie de chaque dissertation publiée, qu'au moins une référence textuelle est réellement mobilisée au service d'une opération argumentative identifiable. Le contrôle ne consiste pas à compter les noms d'auteurs. Il faut établir le passage exact, ce que le narrateur lui fait faire, l'inférence qu'il en tire et la limite de cette inférence.

Le présent document consigne les premiers résultats vérifiables. Il ne prétend pas certifier les citations ni valider les 198 sous-parties.

## Périmètre établi

Le répertoire `scripts/dissertations-v16/` contient 29 fichiers JSON :
- 22 dossiers de dissertation ;
- 7 dossiers de notions, qui ne sont pas des dissertations et ne doivent pas être comptés comme telles.

Les 22 dossiers de dissertation sont :
- `2023-me-paix-justice.json`
- `2024-an-parler-sans-savoir.json`
- `2024-an-rien-dure.json`
- `2025-g1-art-voir.json`
- `2025-g1-douter-raison.json`
- `2025-me-avenir-technique.json`
- `2025-me-besoin-art.json`
- `2025-me-verite.json`
- `2026-ag-etat-injustice.json`
- `2026-ag-humanite-religion.json`
- `2026-an-artiste-sait.json`
- `2026-an-science-utile.json`
- `2026-asie-inconscient-bonheur.json`
- `2026-asie-langage.json`
- `2026-g1-bien-agir.json`
- `2026-g1-nature-besoin.json`
- `2026-me-bonheur-autres.json`
- `2026-me-paroles.json`
- `machine-peut-elle-penser.json`
- `rire-de-tout.json`
- `rire-de-tout-point-de-vue.json`
- `rire-de-tout-universalite.json`

Chaque dossier comporte une copie structurée en introduction, trois parties, conclusion. Les trois parties sont décomposées en neuf sous-parties : 22 × 9 = **198 sous-parties** à contrôler.

Le dépôt contient par ailleurs 20 entrées dans `scripts/copies20-data.json`, dont dix dossiers de dissertation philosophique et dix dossiers de notions. Les pages de dissertations littéraires (notamment les nombreuses pages `bac-dissertation-copie-20-*.html`) constituent un autre ensemble éditorial, à inventorier à partir de leur véritable source de génération. Elles ne sont pas réputées auditées par le présent rapport.

## Premier signal : présence de citations littérales dans les copies V16

Une première lecture mécanique a recherché les segments entre guillemets français ou anglais dans le texte rédigé de chacune des neuf sous-parties. Elle ne certifie ni l'authenticité ni la qualité de l'exploitation ; elle signale seulement les endroits où une citation littérale apparaît visiblement.

| Dossier | Sous-parties comportant au moins un segment entre guillemets |
|---|---|
| 2023-me-paix-justice | II.2 |
| 2024-an-parler-sans-savoir | I.2, I.3, II.1, II.2, II.3, III.2, III.3 |
| 2024-an-rien-dure | I.3, III.1, III.2 |
| 2025-g1-art-voir | I.3, II.2, II.3, III.2 |
| 2025-g1-douter-raison | I.2, II.2, III.1, III.3 |
| 2025-me-avenir-technique | I.2, II.2 |
| 2025-me-besoin-art | II.2, III.1 |
| 2025-me-verite | I.2, II.2, II.3, III.1 |
| 2026-ag-etat-injustice | I.2, III.1 |
| 2026-ag-humanite-religion | II.2, II.3, III.2 |
| 2026-an-artiste-sait | II.2 |
| 2026-an-science-utile | I.2, II.2 |
| 2026-asie-inconscient-bonheur | I.2, II.2, III.3 |
| 2026-asie-langage | II.2, III.2 |
| 2026-g1-bien-agir | I.2, I.3, III.1 |
| 2026-g1-nature-besoin | I.2, III.2 |
| 2026-me-bonheur-autres | I.2, II.2 |
| 2026-me-paroles | aucune dans les neuf sous-parties (une citation apparaît dans l'introduction) |
| machine-peut-elle-penser | I.2, II.2 |
| rire-de-tout | I.2, I.3, II.1, II.2, II.3, III.1, III.3 |
| rire-de-tout-point-de-vue | I.1, I.2, II.1, II.3, III.1, III.2, III.3 |
| rire-de-tout-universalite | I.1, I.2, I.3, II.1, II.2, II.3, III.1, III.2, III.3 |

**Résultat du signalement mécanique : 72 sous-parties sur 198 contiennent au moins un segment entre guillemets.** Les 126 autres sont à examiner : certaines peuvent exploiter une paraphrase précise ou un exemple littéraire ; d'autres peuvent manquer d'un appui textuel identifiable. Il serait incorrect de conclure automatiquement que les 126 sont dépourvues de toute référence.

Ce résultat fait apparaître un problème éditorial réel : plusieurs dossiers V16 enregistrent des citations dans un tableau `citations`, mais celles-ci ne sont pas nécessairement présentes dans la copie, ni distribuées entre les neuf sous-parties. Le tableau de références et la copie rédigée doivent être contrôlés ensemble, et non confondus.

## Premier diagnostic sur le registre des citations

Les 22 dossiers déclarent au total 107 notices dans leur tableau `citations`. Ce nombre ne signifie pas que 107 citations distinctes sont effectivement reproduites et exploitées : plusieurs notices sont des paraphrases, des traductions personnelles, des références à des œuvres sans citation littérale, ou des réemplois de la même citation. Certaines notices attribuent une fonction à plusieurs sous-parties ; d'autres sont introduites dans la copie sans que leur fonction soit explicitée au même endroit.

Quelques cas qui appellent un contrôle prioritaire :
- **2026-asie-langage** : une seule notice de citation pour les neuf sous-parties ; la citation de Kant est explicitement transposée d'un problème de la raison à celui du langage. Il faut vérifier que cette transposition est démontrée et que les autres sous-parties ont des appuis textuels propres.
- **2026-me-paroles** : deux notices, dont une paraphrase d'Austin ; la citation de Racine est dans l'introduction. Les neuf sous-parties doivent être examinées pour savoir si l'absence de citation littérale est compensée par des passages précis de `Phèdre` ou par des analyses suffisamment localisées.
- **2025-me-avenir-technique** et **2026-an-artiste-sait** : deux notices chacune pour neuf sous-parties ; contrôler les endroits où l'argument avance sans passage textuel visible.
- **2023-me-paix-justice**, **2025-me-besoin-art**, **2026-g1-nature-besoin** : le nombre de notices est faible au regard des neuf sous-parties ; rechercher les citations ou scènes textuelles qui sont peut-être exploitées sans être enregistrées.
- **Les trois dissertations sur le rire** : elles ont un nombre de notices plus important, mais leur richesse bibliographique ne garantit pas la précision de l'opération. Les fonctions doivent être vérifiées à même la rédaction. La formule « sourire exterminateur » reste soumise à un examen conceptuel autonome : la copie doit dire ce qui est détruit, par quel mécanisme et en quel sens ; une étiquette sans démonstration sera supprimée.

## Grille obligatoire de validation d'une sous-partie

Pour chaque sous-partie, le rapport détaillé devra fournir :

1. **Proposition défendue** : une phrase qui énonce ce que le narrateur veut établir.
2. **Appui textuel** : citation littérale courte, passage précisément localisé ou scène analysée. Une paraphrase doit être signalée comme telle.
3. **Vérification** : édition, langue originale, page/section/vers/scène ; statut de traduction indiqué.
4. **Opération** : geste réellement effectué sur le texte (distinguer, déplacer, limiter, renverser, éprouver un critère, mettre à l'épreuve une généralisation, etc.).
5. **Analyse des indices** : mots, construction, image, situation ou argument qui autorisent l'opération.
6. **Application au sujet** : lien explicite avec les termes et l'opérateur du sujet.
7. **Inférence** : conclusion effectivement autorisée par le passage.
8. **Limite** : ce que le passage ne prouve pas.
9. **Nécessité** : ce que cette sous-partie apporte que les autres n'apportent pas.

Une sous-partie ne sera validée que si l'appui textuel fait un travail repérable. Une référence en note ou dans le tableau de métadonnées ne remplace pas son exploitation dans la copie.

## Tests qualitatifs à appliquer

- **Suppression du nom** : peut-on décrire l'opération sans invoquer le prestige de l'auteur ?
- **Suppression de la citation** : perd-on une raison, un détail ou une possibilité de lecture précise ?
- **Substitution** : la citation pourrait-elle être remplacée par n'importe quelle phrase sur le même thème ? Si oui, elle est insuffisamment exploitée.
- **Portée** : l'inférence est-elle autorisée par le passage, ou la copie lui fait-elle dire plus ?
- **Double emploi** : la même citation accomplit-elle réellement deux opérations distinctes lorsqu'elle revient ?
- **Répétition** : les sous-parties d'une même copie, ou les copies entre elles, répètent-elles le même geste sans gain ?

## Règles de sélection des nouveaux textes

La recherche dans les bibliothèques philosophiques, littéraires et poétiques, y compris les recueils d'aphorismes, partira d'une opération manquante. Aucun auteur ne sera ajouté pour remplir une case. Les aphorismes seront contrôlés dans leur langue et leur contexte ; une traduction de travail ne sera jamais présentée comme une citation publiée. Un texte littéraire peut être un appui conceptuel à part entière si sa forme, sa scène ou sa construction est analysée.

## Coordination et fichiers réservés

Les PR ouvertes ont été consultées. Ce premier rapport ne modifie aucun fichier source de dissertation. Les dossiers concernés par les PR en cours restent réservés, notamment les trois copies du rire et les fichiers repris par la PR #400 ; les deux copies Verlaine de la PR #394 ne sont pas touchées.

## Étapes restant à accomplir

1. Retrouver la source exacte des pages littéraires `bac-dissertation-copie-20-*.html` et inventorier toutes les copies réellement publiées, sans compter plusieurs pages d'un même recueil comme des dissertations indépendantes lorsqu'elles ne le sont pas.
2. Auditer les neuf sous-parties de chacune des 22 dissertations V16 à partir du texte rédigé et des sources primaires.
3. Auditer les copies littéraires publiées avec le protocole adapté à la dissertation sur œuvre : citation du sujet, passages de l'œuvre, analyse de l'écriture et opération argumentative.
4. Rechercher des textes nouveaux uniquement pour combler les lacunes établies.
5. Réécrire dans des PR distinctes, après coordination avec les fichiers réservés.
6. Exécuter les tests du dépôt et vérifier le rendu public avant toute publication.

**Conclusion provisoire :** la présence d'un tableau de citations dans un dossier V16 ne suffit pas à démontrer que chacune des neuf sous-parties est textuellement fondée. Le contrôle doit porter sur la copie rédigée, passage par passage, et vérifier que chaque référence produit une inférence déterminée.