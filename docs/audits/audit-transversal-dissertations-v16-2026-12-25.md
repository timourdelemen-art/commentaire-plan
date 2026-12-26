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

## Addendum — contrôle primaire de trois apports de la bibliothèque (26 décembre 2026)

Cette vérification porte sur les exemplaires effectivement présents dans la bibliothèque, et non sur des résumés secondaires.

### « Peut-on parler sans savoir ? » — Marc Angenot

L'exemplaire de *Dialogues de sourds. Traité de rhétorique antilogique* (Mille et une nuits, 2008) a été retrouvé et contrôlé. Dans l'introduction, p. 16 de l'édition imprimée (p. 18 du PDF), Angenot demande si les discours et les « camps » idéologiques relèvent tous de la même raison et des mêmes critères de validité rationnelle. La page précédente formule l'hypothèse de coupures entre logiques argumentatives ; la page 17 poursuit l'analyse des discordances entre familles d'esprits. La paraphrase présente dans III.3 est donc fondée : des interlocuteurs peuvent partager une langue sans partager les présupposés et les critères qui rendent un raisonnement recevable.

**Fonction exacte dans la copie :** limiter l'idée que la transparence du locuteur suffirait à assurer la compréhension. Dire « je ne sais pas » peut être honnête sans garantir que l'autre entende cette réserve comme telle. Angenot ne prouve pas que tout dialogue soit impossible ; il oblige à distinguer la réserve énoncée et les conditions argumentatives de sa réception. La notice demeure explicitement une paraphrase, non une citation littérale.

### « Une machine peut-elle penser ? » — Yuk Hui

L'exemplaire de *Kant Machine: Critical Philosophy after AI* (Bloomsbury Academic, 2026) a été contrôlé au chapitre 1, pp. 40–41. Hui décrit la chambre chinoise de Searle, puis soutient rétrospectivement que l'expérience suppose encore une machine conçue de façon mécanique et linéaire, sans prendre en compte le passage de la machine mécanique à la machine cybernétique et récursive.

**Fonction exacte dans la copie :** cette objection ne réfute pas l'argument de Searle et ne démontre pas que les machines comprennent. Elle en limite la portée : le modèle de machine imaginé dans l'expérience de pensée ne suffit pas à clore la question de toutes les architectures possibles. La copie présente correctement le passage comme une paraphrase de Hui, non comme une citation ; elle doit conserver cette réserve et ne pas transformer « récursivité » en preuve de compréhension.

### « L’art peut-il nous apprendre à voir le monde autrement ? » — Merleau-Ponty

L'exemplaire de *Le monde sensible et le monde de l’expression. Cours au Collège de France, notes de 1953* (texte établi et annoté par Emmanuel de Saint Aubert et Stefan Kristensen, MētisPresses, 2011) a été contrôlé à la p. 120, dixième leçon. Le passage exact est : « des possibilités praxiques uniques, individuelles ou exceptionnelles ». Merleau-Ponty oppose ces possibilités aux possibilités motrices communes et acquises, que les apparences peuvent aussi rendre sensibles.

**Fonction exacte dans la copie :** le passage autorise à dire que l'œuvre plastique rend sensible une possibilité singulière de rapport au monde. Il ne prouve pas à lui seul que le spectateur s'approprie cette possibilité ni qu'il saura la transférer dans sa vie quotidienne. La copie marque cette limite ; la démonstration de l'apprentissage par variation du regard repose ensuite sur son propre raisonnement et sur Nietzsche, non sur une extension abusive de Merleau-Ponty.

### Bilan de cette vérification

Les trois ajouts sont désormais rattachés à des passages consultables dans la bibliothèque. Les deux premiers sont des paraphrases explicitement signalées ; le troisième est un fragment cité mot pour mot. Les limites d'inférence sont indiquées afin que les auteurs n'aient pas à porter une conclusion plus large que leurs textes.

## Addendum — révision de l'argument sur l'éternité dans « Comment être heureux, si rien ne dure ? » (26 décembre 2026)

La relecture de III.2 a révélé un risque de glissement : la référence à Spinoza (Éthique, V, 23, scolie) pouvait être comprise comme un renfort direct à l'idée que les joies temporelles demeurent ou deviennent éternelles. Ce n'est pas ce que le passage établit.

La copie a donc été révisée pour distinguer explicitement deux plans :
- Nietzsche (§ 341 du *Gai Savoir*) fournit une épreuve existentielle : pourrais-je vouloir de nouveau cette vie, dans son ensemble ?
- Spinoza ne promet pas la conservation indéfinie des moments ; il distingue l'éternité de toute durée, même prolongée sans fin.

La référence à Spinoza joue désormais le rôle d'une limite conceptuelle, non d'une preuve de la thèse nietzschéenne. Le paragraphe précise aussi que l'épreuve de l'éternel retour ne rend pas toute souffrance acceptable : vouloir revivre une joie ne signifie pas vouloir à nouveau la mort d'un proche. La copie évite ainsi de transformer une exigence philosophique en consolation morale.

**Modification enregistrée :** `scripts/dissertations-v16/2024-an-rien-dure.json`. Cette correction porte sur la fonction argumentative des références et la portée de l'inférence, pas seulement sur le style.

## Addendum — diagnostic du contrôle navigateur (26 décembre 2026)

Le contrôle navigateur de la tentative GitHub Actions `51862372658` n'a pas échoué sur l'affichage responsive : les pages contrôlées à 390, 768 et 1280 pixels ont été parcourues sans débordement signalé dans les journaux. L'échec survient ensuite dans `scripts/check-browser-navigation-etudes.cjs` : le test attendait 28 fiches de dissertation alors que le catalogue généré en contient 29 (`29 !== 28`). Les assertions concernées étaient celles du catalogue, de son filtre « Tout afficher » et du mode sans JavaScript.

Le test a été corrigé pour attendre 29 fiches et tenir compte du nouveau total dans le contrôle de recherche. Il s'agit d'une mise à jour de l'attendu du test, pas d'une suppression de contrôle. **Cette correction doit encore être confirmée par une nouvelle exécution complète de la CI** : le succès n'est pas revendiqué tant que GitHub Actions n'a pas rendu son résultat.

## Addendum — contrôle des répétitions et séparation des sources de Bernhard (26 décembre 2026)

### « Une machine peut-elle penser ? »

La relecture intégrale a repéré une répétition réelle dans II : le paragraphe d'analyse du *Sophiste* était reproduit presque mot pour mot dans le paragraphe suivant, auquel était accolée l'objection de Yuk Hui. La correction distingue désormais trois gestes :
- Platon : proposer le modèle d'une pensée qui se reprend dans un dialogue intérieur, sans en faire la preuve que les machines en seraient incapables ;
- Turing : rappeler la difficulté d'accéder à la pensée d'autrui et demander pourquoi on appliquerait aux machines un critère d'accès intérieur qu'on ne peut satisfaire pour les autres humains ;
- Yuk Hui : demander si le modèle linéaire et mécanique de machine présupposé par la chambre chinoise épuise les formes possibles d'organisation artificielle.

La répétition a été supprimée, le titre de II a été ajusté à son véritable objet (« Comprendre, ce n'est pas seulement manipuler des signes »), et la notice de Turing précise maintenant ses deux fonctions. L'objection de Hui demeure une limite de portée, non une démonstration de compréhension artificielle.

### « Peut-on rire de tout ? » : deux scènes de Bernhard à ne pas confondre

La notice de source a été complétée pour Roustang, dont le passage de l'avant-propos est effectivement mobilisé en III.1. Pour Bernhard, il faut distinguer :
- dans *Extinction*, le ressassement de Murau autour des pulls tricotés par ses sœurs, utilisé en III.2 pour montrer comment le grief se retourne contre celui qui le répète ;
- dans le même roman, le passage distinct sur l'« art de l'exagération » et le rire de Gambetti (repères p. 385-386), qui n'est pas le passage des pulls ;
- dans *Le Neveu de Wittgenstein*, la scène hospitalière de la bouteille urinale, qui constitue encore un autre ressort comique.

La notice de la copie indique désormais explicitement que la page française du passage des pulls n'a pas été vérifiée et qu'aucune citation littérale ni pagination ne doit être ajoutée avant consultation de l'édition primaire. Le passage hospitalier du *Neveu de Wittgenstein* reste également une paraphrase dont la pagination française est à contrôler. Les trois scènes ne doivent pas être fusionnées sous l'étiquette générale de « répétition » : chacune a son mécanisme et son effet propres.

## Addendum — rectification historique de l'exemple de L'Aquila (26 décembre 2026)

La relecture de *Peut-on parler sans savoir ?* a conduit à préciser l'exemple d'ouverture. La formulation précédente (« les experts sont condamnés, puis acquittés en appel, sauf celui qui avait rassuré la ville ») était trop sommaire : elle pouvait laisser croire que les sept personnes étaient des scientifiques et omettait l'issue définitive de la procédure.

La copie distingue maintenant :
- la réunion de la Commission nationale italienne des grands risques, le 31 mars 2009, après plusieurs semaines de secousses ;
- le séisme du 6 avril 2009 et ses 309 morts ;
- la condamnation en première instance des sept personnes mises en cause ;
- l'acquittement en appel des six scientifiques, tandis que Bernardo De Bernardinis, responsable de la communication à la Protection civile, voit sa condamnation réduite à deux ans ; cette condamnation est confirmée par la Cour de cassation le 20 novembre 2015.

Le point philosophique est également rectifié : le procès ne portait pas sur l'incapacité de prédire exactement la date d'un séisme, mais sur l'évaluation du risque et sa communication. La scène ne doit donc pas servir à condamner l'ignorance scientifique ; elle met à l'épreuve la différence entre annoncer une incertitude et rassurer comme si le risque était écarté.

**Sources de contrôle :** OCDE, *Scientific Advice for Policy Making* (2015), encadré « The L'Aquila Case », pp. 27-28 ; *Nature Geoscience*, « Communication at risk » (31 janvier 2013) ; David Alexander, « Reflections on the L’Aquila trial and the social dimensions of disaster risk », *Disaster Prevention and Management*, 28/4 (2019). Ces sources sont consignées dans `source_checks` de la copie.

## Addendum — réintégration de la scène des moufles de *La Plâtrière* (26 décembre 2026)

La recherche a retrouvé le passage demandé dans *Das Kalkwerk* : la femme de Konrad tricote pendant des mois une seule paire de moufles, défait le travail presque achevé, change de couleur et recommence ; Konrad doit les essayer des centaines de fois, tout en prétendant les aimer alors qu'il les déteste. Le passage est repéré dans l'édition allemande Suhrkamp, pp. 140-141. Une étude universitaire reproduit et référence le texte allemand à cette pagination ; la pagination de la traduction française de Louise Servicen (Gallimard, 1974) n'a pas encore été contrôlée.

La scène remplace désormais, dans III.2 de *Peut-on rire de tout ?*, le passage insuffisamment vérifié des pulls de Murau dans *Extinction*. Le geste littéraire est plus précis : le tricot et l'étude de Konrad sur l'ouïe sont deux entreprises interminables qui se recommencent ; Konrad reproche à sa femme une obstination qu'il partage, tout en dissimulant son aversion pour les moufles. Le comique tient à cette symétrie, à la répétition et au mensonge qui la prolonge. Il ne faut pas réduire la scène à une simple « compulsion de répétition » freudienne ni en tirer un diagnostic clinique.

Les trois scènes de Bernhard sont désormais réparties selon des fonctions distinctes :
- *La Plâtrière* : répétition matérielle, symétrie des deux entreprises et mensonge de Konrad ;
- *Extinction* : art de l'exagération et retournement du discours de Murau sous le rire de Gambetti ;
- *Le Neveu de Wittgenstein* : répétition sonore dans la chambre d'hôpital et escalade de l'irritation du narrateur.

La copie principale paraphrase le passage des moufles et ne donne aucune citation française ni pagination française non vérifiée. La notice de source signale explicitement cette réserve.

## Addendum — *La Plâtrière* : raconter le roman et traduire les moufles depuis l'allemand (26 décembre 2026)

La version précédente de III.2 mentionnait la paire de moufles comme une anecdote isolée. C'était insuffisant : le comique ne devient intelligible qu'à l'intérieur de l'intrigue et de la forme narrative du roman.

La copie raconte désormais le cadre : le meurtre de l'épouse de Konrad, clouée à un fauteuil roulant ; l'enquête menée par un représentant d'assurance auprès de ceux qui ont connu le couple ; les témoignages contradictoires ; le retrait des époux dans une ancienne usine à chaux ; le projet d'une étude totale sur l'ouïe, poursuivi pendant plus de vingt ans sans parvenir à être écrit. La scène du tricot est ainsi replacée dans le dispositif du roman : la femme défait et recommence les moufles, tandis que Konrad accumule et reprend sans fin les matériaux de son étude.

Deux fragments allemands sont maintenant donnés avec traduction française personnelle :
- « sie strickt und strickt und trennt auf und strickt wieder und trennt wieder auf » : « elle tricote, tricote encore, défait, retricote, puis défait de nouveau » ;
- « obwohl ich die Fäustlinge hasse » : « alors que je déteste les moufles ».

Les fragments sont reproduits par Edit Kovács, « Das Kalk-Werk und die Studie. Zu Thomas Bernhards Roman », pp. 105-106, qui renvoie à l'édition allemande de *Das Kalkwerk*, Suhrkamp 1970, pp. 140-141. Les traductions françaises sont les nôtres, et non des citations de la traduction publiée par Louise Servicen. La pagination française n'est pas affirmée.

L'analyse ne réduit pas le passage à une « compulsion de répétition » : elle décrit la symétrie formelle entre le tricot et l'étude, puis le retournement du jugement de Konrad contre lui-même. Elle garde enfin la dissymétrie essentielle : la répétition est comique, mais elle s'inscrit dans un huis clos violent qui conduit au meurtre. Le rire ne doit donc pas effacer la gravité du roman.

**Références de contrôle :** Thomas Bernhard, *Das Kalkwerk*, Suhrkamp, 1970, pp. 140-141 ; Edit Kovács, « Das Kalk-Werk und die Studie. Zu Thomas Bernhards Roman », pp. 105-106 ; présentation de l'œuvre par les archives officielles Thomas Bernhard. La notice de source de la copie distingue explicitement le texte allemand, la traduction personnelle et la paraphrase narrative.

## Addendum — Bernhard : faire entendre l'allemand et raconter les situations (26 décembre 2026)

La demande de renforcer les passages de Bernhard a conduit à deux interventions supplémentaires, avec distinction explicite entre fragments allemands vérifiés, traductions personnelles et paraphrase du récit.

### *Wittgensteins Neffe* : la bouteille urinaire n'est pas une anecdote détachée de l'amitié

Dans III.2 de *Universalité du rire*, le passage est maintenant situé dans le récit : le narrateur est hospitalisé dans le service des malades des poumons ; Paul Wittgenstein se trouve dans l'établissement psychiatrique voisin. Leur amitié, leur passion commune pour l'observation et leur marginalité donnent son arrière-plan au livre. La scène nocturne du voisin de lit fait entendre un bruit minuscule, répété, contre la table de nuit. Le narrateur lui a déjà expliqué comment éviter ce bruit, mais le voisin recommence ; le narrateur recommence à son tour ses remontrances.

Fragment allemand : « stieß er meistens mit der Urinflasche an mein Eisennachtkästchen ».

Traduction personnelle : « il heurtait le plus souvent ma petite table de nuit en fer avec la bouteille urinaire ».

Le fragment et la pagination de l'édition allemande (p. 23) sont contrôlés par Olivia Vrabl, *Klangliche Konstituierung des Räumlichen. Musikwissenschaftliche Raumkonzepte in der Prosa Thomas Bernhards*, thèse, Université de Vienne, 2013, chapitre 5.2.5, pp. 111-112. La copie n'invente pas de pagination pour la traduction française. Le ressort est double : disproportion entre le bruit et la colère, puis symétrie des répétitions — le voisin répète son geste, le narrateur son sermon. Le passage est replacé dans le livre sur l'amitié et la mort ; il ne sert pas à faire oublier que le narrateur, par peur, ne rend pas visite à Paul mourant.

### *Extinction* : l'exagération revient sur celui qui l'énonce

Dans III.1 de *D'où rit-on ?*, le passage de Murau et Gambetti est désormais raconté comme une scène d'enseignement : Murau expose à son élève l'art d'exagérer, pousse la formule, puis la reprend dans le mouvement même de son récit ; le rire de Gambetti lui revient comme un écho. Le fragment allemand retenu est : « Um etwas begreiflich zu machen, müssen wir übertreiben ».

Traduction personnelle : « Pour rendre quelque chose intelligible, nous devons exagérer ».

Le texte allemand et le contexte de la scène sont contrôlés dans le dossier éditorial de Suhrkamp, « Wie übersetzt man Thomas Bernhard seiner Natur gemäß? Teil 4 », qui reproduit le passage. L'analyse insiste sur l'auto-retour : Murau ne se place pas au-dessus de son procédé, il en devient lui-même l'objet. La phrase ne doit pas être présentée comme une maxime générale indépendante de la scène ; le récit la relance et la corrige.

### *La Plâtrière* : précision de la source

Le contrôle d'Edit Kovács permet de préciser que la répétition du tricot n'est pas seulement la reprise d'un motif : les couleurs se succèdent, le travail est défait, le même gant doit être essayé des centaines de fois, et la répétition envahit jusqu'aux cauchemars de Konrad. L'article montre aussi que cette activité rythmique détourne Konrad de l'acte qu'il ne parvient pas à accomplir : écrire son étude. Il rapproche enfin l'inachèvement de l'étude de la narration elle-même, qui rassemble des témoignages contradictoires sans résoudre définitivement le meurtre. La copie conserve la scène racontée et la traduction brève, mais le commentaire devra éviter de rabattre toute cette architecture sur la seule « compulsion de répétition ».

**Références de contrôle :** Olivia Vrabl, thèse citée ci-dessus ; édition critique en ligne de *Wittgensteins Neffe* (Österreichische Akademie der Wissenschaften, texte de référence fondé sur l'édition autorisée de 1983) ; Logbuch Suhrkamp, dossier sur la traduction de Bernhard ; Edit Kovács, « Das Kalk-Werk und die Studie. Zu Thomas Bernhards Roman », pp. 105-108.



## Addendum — *Extinction* : le tricot des sœurs (26 décembre 2026)

La référence au tricot dans *Extinction* a été retrouvée et distinguée de la scène des moufles de *La Plâtrière*. Dans le portrait de Caecilia et Amalia, Murau insiste sur leurs gestes simultanés et sur leur incapacité à être séparées, puis décrit leur activité hivernale : elles passent une grande partie de leur temps à tricoter des gilets destinés à leurs frères, mais aucun ne leur va et le résultat est constamment raté.

**Source et limite de vérification.** Ersel Kayaoglu, *Die Frauenfiguren in Thomas Bernhards Werk. Die Verdrängung der Frau*, mémoire de master, Université d'Istanbul, 1995, p. 87, note 201, reproduit le passage allemand et le rapporte à *Auslöschung*, p. 100. L'édition primaire n'a pas été directement consultée ici ; la copie publique paraphrase donc la scène et ne présente pas les phrases comme des citations vérifiées. La scène est située en hiver ; aucune mention de Noël n'est établie. Toute mention d'un cadeau sous le sapin ou d'un essayage collectif à Noël a été supprimée.

**Opération littéraire.** Le premier mouvement pousse la proximité des sœurs jusqu'à la chute triviale des toilettes ; le second oppose la durée de l'activité à son échec répété. Mais le portrait est filtré par l'hostilité de Murau. L'analyse ne prend pas ses jugements sur ses sœurs pour une description objective et ne transforme pas le passage en caricature simplement misogyne. Le comique tient aussi à l'acharnement verbal du narrateur, qui convertit chaque détail en preuve à charge.

Cette scène d'*Extinction* est distincte de *La Plâtrière* (*Das Kalkwerk*) : dans ce roman, le tricot des moufles et l'étude inachevée de Konrad se répondent comme deux activités recommencées ; dans *Extinction*, le passage des sœurs relève du portrait satirique, de la disproportion et du filtre subjectif de Murau.

**Publication pédagogique.** Une page de commentaire littéraire d'entraînement a été créée : bac-commentaire-bernhard-extinction.html, reliée depuis bac-commentaire.html. Elle donne la référence de l'extrait (p. 100), le contexte romanesque, une problématique, trois mouvements et un commentaire rédigé. Le texte de Bernhard n'y est pas reproduit ; l'élève doit travailler avec son exemplaire.

**Référence de contrôle en ligne :** Ersel Kayaoglu, thèse de master, dépôt de l'Université d'Istanbul, p. 87, note 201, reproduisant le passage et renvoyant à *Auslöschung*, p. 100.


## Addendum — correction de l'exploitation de Deleuze (26 décembre 2026)

La remarque selon laquelle Deleuze était cité sans que le lien entre rire et tragique soit suffisamment expliqué était fondée. Les trois copies ont été reprises : le tragique deleuzien est désormais défini comme affirmation joyeuse du multiple, et le rire est décrit comme puissance de transmutation de la souffrance en joie, sans négation ni consolation. La distinction avec l'approbation tragique de Rosset est explicitée ; les deux notions ne sont plus confondues.

Dans la copie sur Bernhard, l'application de *Différence et répétition* à la scène de la bouteille urinaire est expressément limitée : la répétition comique est lue dans le redoublement du geste du voisin et du sermon du narrateur ; la maladie et la mort de Paul forment le contexte tragique du roman, mais ne suffisent pas à établir une répétition tragique au sens technique de Deleuze.

Le détail des contrôles, des références et des modifications figure dans `docs/audits/operations-argumentatives-bibliotheque-v16-2026-12-26.md`.
