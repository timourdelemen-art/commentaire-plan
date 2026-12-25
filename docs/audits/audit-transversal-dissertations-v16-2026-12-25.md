# Audit transversal des dissertations V16 — 25 décembre 2026

## Périmètre

Le dépôt contient 29 sources JSON dans `scripts/dissertations-v16/`. Le générateur autonome publie neuf pages de copies complètes : `2023-me-paix-justice`, `2024-an-parler-sans-savoir`, `2024-an-rien-dure`, `2025-g1-art-voir`, `2025-g1-douter-raison`, `machine-peut-elle-penser`, et les trois copies sur le rire. Les vingt autres sources alimentent les parcours et contenus du générateur ; elles ne doivent pas être confondues avec les neuf pages autonomes.

La première passe a porté sur les 29 sources : structure des trois réponses, transitions, opération annoncée en III, cas d’épreuve, articulation des références et fonctions déclarées des citations. Les corrections ci-dessous sont déjà enregistrées sur la branche de travail. Cet audit ne prétend pas remplacer la vérification primaire, édition par édition, de chaque citation et de chaque fait historique.

## Règle de contrôle appliquée

Une référence n’est pas validée parce qu’elle parle du même thème. Il faut pouvoir préciser :
1. l’opération qu’elle accomplit dans le raisonnement (distinction, déplacement, renversement, limitation, mise à l’épreuve) ;
2. le passage ou le détail concret qui rend cette opération visible ;
3. ce que la référence permet d’établir et ce qu’elle ne permet pas de conclure ;
4. la relation exacte entre l’analyse, la situation et la réponse au sujet.

Pour chaque sous-partie, contrôler également que l’ouverture pose une thèse, que l’analyse la justifie, que le cas l’éprouve réellement, et que la phrase de portée formule une limite déterminée. Une transition doit faire apparaître pourquoi la réponse suivante devient nécessaire.

## Corrections effectuées

### 1. « Peut-on rire de tout ? » — `rire-de-tout.json`

- Remplacement du passage III.3 qui faisait reposer la distinction sur le « sourire exterminateur » de Cioran, expression insuffisamment analysée pour soutenir une théorie du rire.
- Nietzsche est maintenant situé dans « De la lecture et de l’écriture » (I, *Ainsi parlait Zarathoustra*) : « tuer » signifie défaire « l’esprit de pesanteur », non supprimer une personne.
- Rosset est mobilisé pour distinguer le rire qui détruit au nom de principes qu’il laisse subsister du rire exterminateur qui détruit sans justification ni perspective compensatrice.
- La fiche, les tests et les notices de citations ont été réalignés ; la référence à Cioran qui ne soutenait plus le passage a été retirée.

### 2. « D’où rit-on ? » — `rire-de-tout-point-de-vue.json`

- Réparation de la structure : les analyses Spinoza–Schopenhauer et Aristote–Shaftesbury avaient été déplacées par erreur hors de I.2 et I.3.
- Spinoza distingue la dérision liée à la haine du rire et du badinage comme formes de joie ; Schopenhauer déplace le comique de la personne visée vers le décalage entre perception intuitive et concept.
- Aristote distingue l’homme enjoué du bouffon par la mesure et la convenance ; Shaftesbury fait du ridicule une épreuve critique des prétentions.
- Suppression de l’inférence non démontrée selon laquelle celui qui saurait tout ne serait plus surpris.
- III.3 distingue désormais la destruction d’une prétention de l’anéantissement sans critère. Les champs de contrôle et les intitulés ont été réalignés.

### 3. « Universalité du rire » — `rire-de-tout-universalite.json`

- Remplacement des étiquettes insuffisamment explicites « rire long » et « rire court » par leur définition opératoire : rire qui donne les raisons de sa destruction et laisse subsister des principes / rire qui détruit sans attendu ni perspective compensatrice.
- Correction des repères de *Logique du pire* : la distinction est située p. 473-475 ; la différence entre le plaisir du rire et l’approbation tragique elle-même, p. 479-480.
- Correction du lieu de la formule de Nietzsche : elle apparaît dans « De la lecture et de l’écriture » (I), avant d’être rappelée dans « La fête de l’âne » (IV).
- Les notices de citation et la fiche III ont été mises en cohérence avec le paragraphe révisé.

### 4. « Comment être heureux, si rien ne dure ? » — `2024-an-rien-dure.json`

- Correction d’un glissement conceptuel dans l’usage de Spinoza : l’éternité spinoziste ne signifie pas que les plaisirs ou les souvenirs se prolongent indéfiniment.
- Le passage distingue désormais explicitement éternité et durée, et borne la portée de la référence : elle empêche de mesurer toute valeur à sa durée, mais ne prouve pas qu’une joie sensible devienne éternelle.

## Inventaire des 29 sources examinées

| Source | Sujet | Point de contrôle de la première passe |
|---|---|---|
| `rire-de-tout.json` | Peut-on rire de tout ? | III.3, Nietzsche / Rosset, opération et citations corrigées |
| `notion-raison.json` | Suffit-il d’avoir raison pour convaincre ? | Distinguer validité, persuasion et examen effectif par l’auditeur |
| `2026-me-paroles.json` | Avons-nous la maîtrise de nos paroles ? | Distinguer choix des mots, production du sens et responsabilité de l’interprétation |
| `notion-verite.json` | La vérité | Contrôler le passage de la validité à l’accès au vrai et les exemples scientifiques |
| `notion-travail.json` | Le travail nous rend-il plus humain ? | Distinguer maîtrise de la tâche, utilité sociale et reconnaissance |
| `notion-liberte.json` | S’engager, est-ce renoncer à sa liberté ? | Distinguer réduction des possibles, autonomie et révision raisonnée d’une promesse |
| `notion-temps.json` | Le temps est-il nécessairement destructeur ? | Ne pas confondre mesure temporelle et cause efficiente du changement |
| `2025-me-verite.json` | La vérité | Distinguer possession d’une idée vraie, preuve, persuasion et correction |
| `notion-technique.json` | Ce qui est techniquement possible est-il toujours souhaitable ? | Distinguer possibilité, usage, effets irréversibles et décision corrigible |
| `2026-asie-langage.json` | Sommes-nous prisonniers du langage ? | Distinguer condition de la pensée, enfermement et transformation collective des usages |
| `2025-g1-art-voir.json` | L’art peut-il nous apprendre à voir le monde autrement ? | Distinguer découverte d’un aspect, nouvelle habitude et capacité de varier son regard |
| `2024-an-rien-dure.json` | Comment être heureux, si rien ne dure ? | Usage de Spinoza corrigé : éternité ≠ durée indéfinie |
| `2025-me-besoin-art.json` | Avons-nous besoin d’art ? | Distinguer besoin vital, fonction humaine de mise en forme et spécificité de l’œuvre |
| `notion-inconscient.json` | L’idée d’inconscient remet-elle en cause la responsabilité ? | Distinguer ignorance des mobiles, connaissance des circonstances et maîtrise de l’acte |
| `2026-an-artiste-sait.json` | L’artiste sait-il ce qu’il fait ? | Distinguer savoir préalable, jugement en train de faire et reconnaissance de l’œuvre |
| `2026-g1-nature-besoin.json` | La nature a-t-elle besoin de nous ? | Distinguer nature comme ensemble, vivants singuliers et milieux façonnés |
| `2023-me-paix-justice.json` | Vouloir la paix, est-ce vouloir la justice ? | Distinguer amnistie, reconnaissance, sanction et pardon des victimes |
| `2026-g1-bien-agir.json` | Peut-on être certain d’avoir bien agi ? | Distinguer intention consciente, mobile réel, conséquences et certitude morale |
| `2026-me-bonheur-autres.json` | Peut-on être heureux quand les autres ne le sont pas ? | Distinguer satisfaction individuelle, liens affectifs et responsabilité envers les inconnus |
| `2025-g1-douter-raison.json` | Peut-on douter des pouvoirs de la raison ? | Borner la portée de Gödel aux systèmes formels concernés, sans généraliser à toute raison |
| `rire-de-tout-point-de-vue.json` | D’où rit-on ? | Structure I.2-I.3 et III.3 réparées ; opérations rendues explicites |
| `2026-ag-etat-injustice.json` | Revient-il principalement à l’État de lutter contre l’injustice ? | Distinguer tiers impartial, jugement citoyen et contrôle institutionnel de l’État |
| `2025-me-avenir-technique.json` | Notre avenir dépend-il de la technique ? | Distinguer dépendance matérielle, décision d’usage et dépendances d’infrastructure |
| `machine-peut-elle-penser.json` | Une machine peut-elle penser ? | Séparer performance, compréhension et conscience ; borner Turing, Searle et les indicateurs |
| `2026-ag-humanite-religion.json` | Peut-on concevoir une humanité sans religion ? | Distinguer définition de l’humain, genèse des religions et fonctions symboliques |
| `2026-an-science-utile.json` | La science doit-elle être utile ? | Distinguer choix des priorités, norme de vérité et responsabilité de diffusion |
| `2024-an-parler-sans-savoir.json` | Peut-on parler sans savoir ? | Distinguer sens, assertion, degré d’assurance et déclaration d’incertitude |
| `rire-de-tout-universalite.json` | Peut-on rire de tout ? | Rosset redéfini sans jargon opaque ; pagination et Nietzsche corrigés |
| `2026-asie-inconscient-bonheur.json` | Faut-il être inconscient pour être heureux ? | Distinguer inattention, connaissance, anticipation inquiète et compréhension du malheur |

## État de publication

Les corrections sont des modifications de branche, pas une publication sur le domaine public. La fusion et le déploiement ne seront annoncés qu’après réussite des contrôles de construction, du contrôle pédagogique et du parcours navigateur, puis vérification du site public.
