# Audit éditorial et publication — « Peut-on rire de tout ? »

Date : 25 décembre 2026  
Dépôt : `timourdelemen-art/commentaire-plan`

## Copies contrôlées

| Version | Source | Texte de la copie | Références |
|---|---|---:|---:|
| Le rire peut tout atteindre | `rire-de-tout.json` | 1 084 mots environ | 5 |
| Trois points de vue | `rire-de-tout-point-de-vue.json` | 1 163 mots environ | 8 |
| Universalité du rire | `rire-de-tout-universalite.json` | 1 199 mots environ | 17 |

Les trois sources comportent une introduction, trois parties de trois sous-parties et une conclusion. Les références bibliographiques enregistrées correspondent aux formulations effectivement présentes dans les copies. Le contrôle automatisé de présence des citations ne signale plus de référence orpheline.

## Correction de cohérence effectuée

Dans `rire-de-tout-point-de-vue.json`, la notice de Hobbes enregistrait une formulation plus longue que celle citée dans le texte. Elle est désormais alignée sur « gloire soudaine », avec la mention explicite qu’il s’agit d’une traduction de travail de « Sudden Glory ». La correction évite de faire passer une traduction personnelle pour une citation française d’édition.

## Contrôles de fond et réserves

- Shaftesbury : distinction vérifiée dans *Sensus Communis*, partie IV, section I (1709), entre chercher à provoquer le rire sur toute chose et discerner ce qui mérite justement d’être raillé.
- Hazlitt : formulation vérifiée dans « On Wit and Humour », *Lectures on the English Comic Writers*, lecture I (1819) : le plaisir de l’un peut être la mort de l’autre.
- Bernhard, *La Plâtrière* : la scène du tricot et du traité sur l’ouïe est une paraphrase, non une citation directe. Elle ne doit pas être présentée comme une citation textuelle ni assortie d’une pagination non contrôlée dans l’édition française.
- Queneau, *Les Œuvres complètes de Sally Mara* : non intégré, conformément à l’abandon de cette piste dans l’échange de travail.
- Le contrôle automatique des chaînes de citation vérifie la concordance entre notice et copie ; il ne remplace pas la vérification philologique de chaque traduction et de chaque contexte.

## Correctif de test indépendant

Le test navigateur de huit pages attendait encore 16 paragraphes pour six commentaires, alors que chacun en contient 13 : introduction, neuf sous-parties, deux transitions et conclusion. Les huit pages contrôlées ont maintenant des attentes cohérentes avec leur structure réelle (13 paragraphes chacune). Les nombres de fonctions restent inchangés (39 à 48 selon la page) ; pour Rimbaud, les 36 vers du poème et les trois onglets restent contrôlés. Le correctif du test ne modifie aucune page publiée ni aucun poème ; les révisions éditoriales des trois copies sont consignées séparément ci-dessous.

## Améliorations éditoriales ajoutées après le premier contrôle

- La sous-partie II.1 de la copie « Trois points de vue » distingue désormais deux fonctions collectives du rire : chez Bergson, une correction sociale qui peut humilier sans être juste ; chez Bakhtine, le rire carnavalesque qui vise aussi les rieurs et renverse les hiérarchies. La notice Bakhtine est une paraphrase, non une citation littérale.
- Dans les trois copies, la formule de Cioran sur le « sourire exterminateur » est immédiatement expliquée par la perte de la « passion de la saveur » : le rire ne vise pas nécessairement une victime, il peut accompagner l’épuisement du goût même du monde.
- Dans la copie « Universalité du rire », les étiquettes « rire long » et « rire court » ont été retirées. La distinction de Rosset est exposée directement : l’ironie dénonce au nom de principes qui subsistent ; l’humour peut détruire sans proposer de valeur de remplacement. Cette reformulation a été contrôlée dans l’exemplaire numérique de *Logique du pire*, p. 174-175.
- La sous-partie sur Konrad et les moufles dans *La Plâtrière* a été condensée : quatre phrases font désormais apparaître le parallélisme entre l’obstination de sa femme et la sienne, puis le retournement du ridicule. Les copies ont été resserrées pour respecter la règle des sous-parties brèves ; les trois textes sont désormais autour de 1 100–1 200 mots.

## Publication

Ce rapport constate l'audit éditorial et les corrections ci-dessus. Il ne déclare pas les contrôles CI réussis ni la mise en production accomplie : ces deux points doivent être confirmés par les workflows et le déploiement Netlify de cette branche, puis par la vérification des pages publiques.


## Addendum — dépouillement de *The Oxford Book of Aphorisms* (John Gross)

Le recueil est présent dans la bibliothèque sous forme de PDF : John Gross (éd.), *The Oxford Book of Aphorisms*, Oxford University Press, 2003. Le dépouillement ciblé du chapitre « The Human Comedy » (p. 277–279) a permis de distinguer les aphorismes effectivement retenus par l’anthologie de ceux qui figurent seulement dans les textes sources.

### Intégrations retenues

- **Baltasar Gracián, Oráculo manual, § 209** : l’anthologie donne « He is as great a fool that laughs at all as he that weeps at all » (p. 278). L’aphorisme est intégré à I.3 de « Le rire peut tout atteindre » pour montrer que rire de tout peut relever d’une incapacité à discerner, symétrique de celle qui consiste à pleurer de tout. La copie utilise une traduction française de travail à partir de l’espagnol ; elle n’est pas présentée comme une traduction publiée.
- **Bernard Berenson, carnet (1893 selon Gross)** : « You can parody and make fun of almost anything, but that does not turn the universe into a caricature » (p. 278). Intégré à III.3 de la même copie : pouvoir parodier chaque chose ne signifie pas que le réel tout entier se réduise à une caricature. La provenance primaire du carnet de 1893 n’a pas été retrouvée ; la notice indique expressément que l’attribution est celle de l’anthologie.
- **William Hazlitt** : Gross retient « Some one is generally sure to be the sufferer by a joke » (p. 278). La formulation est désormais utilisée dans « Universalité du rire », II.1, avec traduction personnelle et référence à la première conférence « On Wit and Humour » de *Lectures on the English Comic Writers*. La phrase souvent citée juste après dans le texte original — « What is sport to one, is death to another » — appartient bien à la même conférence, mais **elle n’est pas l’aphorisme imprimé par Gross**. La copie n’attribue donc plus à l’anthologie une formulation qu’elle n’a pas retenue.
- **Miguel de Cervantes** : l’anthologie cite (p. 279) le retournement des plaisanteries contre ceux qui voulaient rire d’autrui. La source espagnole a été localisée dans *Don Quijote*, deuxième partie, chapitre XLIX, dans la scène de Sancho gouverneur. Une paraphrase est intégrée à II.3 de « Trois points de vue » : le rire peut revenir sur celui qui croyait en maîtriser la cible.

### Aphorismes examinés mais non intégrés

- **Jules Renard** : « Look for the ridiculous in everything and you will find it » (p. 277). Trop proche d’une simple règle de recherche du risible ; Gracián et Berenson permettent une véritable distinction conceptuelle.
- **Gorgias** : l’alternance entre rire et sérieux comme armes contre l’adversaire (p. 278). Intéressant pour une dissertation sur le conflit et la polémique, mais redondant dans la copie actuelle sur le groupe après Bergson et Bakhtine.
- **Orwell** : la plaisanterie ne dégrade pas l’homme, elle lui rappelle qu’il est déjà dégradé (p. 279). Formule forte mais trop générale et moralement équivoque pour être utilisée sans un contexte plus ample.
- **Swift, Shaw et Twain** : les rapports entre farce, tragédie, mort et tristesse (p. 279). Pistes intéressantes pour une autre copie, mais elles ne renforcent pas ici les démonstrations autant que les quatre intégrations retenues.

### Rectification bibliographique importante

Le premier relevé de travail avait attribué à Hazlitt la formule « What is sport to one, is death to another » comme si elle était l’aphorisme du recueil. Elle est bien attestée dans la conférence originale de Hazlitt, immédiatement après « Some one is generally sure to be the sufferer by a joke », mais Gross n’a retenu dans son anthologie que cette dernière phrase. Les notices et les copies sont maintenant alignées sur cette distinction. Le chapitre de Cervantes est également précisé : deuxième partie, chapitre XLIX, et non chapitre XII.

### Bilan éditorial

Le recueil n’est pas utilisé comme un réservoir de jolies phrases. Les quatre apports retenus remplissent quatre fonctions différentes : limiter le rire sans discernement (Gracián), distinguer la cible locale et la totalité du réel (Berenson), rendre visible la dissymétrie entre le plaisir et la souffrance (Hazlitt), et montrer le retournement du rire contre son auteur (Cervantes). Les références de traduction et les limites de provenance restent explicites dans les notices de production.


## Addendum — contrôle du passage hospitalier de Bernhard et audit des problématiques

### Le passage de l'urinal est retrouvé

Le souvenir concerne bien *Le Neveu de Wittgenstein. Une amitié* (*Wittgensteins Neffe*, 1982), et non *La Plâtrière*. Le mot allemand est **Urinflasche** : il s'agit d'une bouteille urinale utilisée par le voisin de lit, pas d'un urinoir fixe.

Dans le passage, le voisin heurte à plusieurs reprises la bouteille contre la table de nuit métallique. Le narrateur lui a pourtant expliqué plusieurs fois comment la tenir sans faire de bruit ; chaque nouvel incident déclenche de sa part une nouvelle remontrance furieuse. Le texte allemand est référencé p. 23 de l'édition Suhrkamp consultée par Olivia Vrabl, *Klangliche Konstituierung des Räumlichen* (thèse, Université de Vienne, 2013), note 254. La page française de la traduction Jean-Claude Hémery n'est pas encore contrôlée : ne pas reporter automatiquement la pagination allemande dans la bibliographie française.

**Fonction comique à retenir :** le détail corporel et sonore est minuscule au regard de la situation hospitalière, où des malades meurent dans les chambres voisines ; pourtant il devient pour le narrateur une affaire capitale. Surtout, sa répétition n'est pas seulement celle du voisin : le narrateur répète ses consignes et ses « conférences » furieuses. Il devient à son tour prisonnier du bruit qu'il prétend corriger. Le rire vient de la disproportion, de la répétition et du retournement du reproche contre celui qui le formule. Il ne faut pas réduire la scène à une simple « compulsion de répétition » freudienne : le ressort littéraire est aussi l'escalade de l'irritation et l'auto-exposition involontaire du narrateur.

La scène est une candidate sérieuse pour la copie sur l'universalité du rire, mais elle ne doit pas être ajoutée comme une quatrième illustration. Elle peut remplacer ou resserrer un exemple si l'on choisit de faire de l'auto-ridiculisation du juge le cœur de la sous-partie sur Bernhard. Le passage des moufles dans *La Plâtrière* conserve une autre fonction : Konrad reproche à sa femme une obstination qu'il manifeste lui-même dans son étude. Les deux scènes ne sont donc pas interchangeables.

### Diagnostic éditorial des trois problématiques

1. **« Le rire peut tout atteindre »** — La distinction entre possibilité et légitimité est pertinente, mais « ce qui compte » et « la valeur de ce qu'il met en jeu » sont abstraits. Formulation à tester : **« Peut-on rire de tout sans faire de tout une cible ? »** Elle garde le sujet dans ses termes, tout en introduisant la différence entre rendre risible et réduire à une cible.

2. **« D'où rit-on ? »** — La problématique actuelle (« Si celui qui rit appartient à l'ensemble dont il rit, d'où peut-il prendre la distance nécessaire pour l'atteindre ? ») est séduisante mais déplace le sujet vers une question du point de vue extérieur et de la totalité. Le pronom « l'atteindre » reste en outre équivoque. Formulation à tester : **« Peut-on rire de tout sans s'excepter soi-même du ridicule ? »** Elle conserve le problème du surplomb, rend le groupe philosophiquement nécessaire et ramène le sujet à l'épreuve du rieur.

3. **« Universalité du rire »** — La problématique actuelle (« Si tout peut devenir risible, le rire peut-il pour autant se passer de ce qui, en toute chose, résiste à la dérision ? ») est la plus claire dans sa progression, mais « ce qui résiste » reste conceptuel et la question peut sembler porter sur une condition abstraite du rire. Formulation à tester : **« Si tout devient risible, qu'est-ce qui nous fera encore rire ? »** Cette pointe conserve le sujet et fait apparaître le paradoxe de la dérision généralisée.

Ces formulations sont des propositions de travail, non des textes publiés. Avant remplacement, chaque introduction, annonce de plan, transition et conclusion devra être réalignée sur la formulation retenue ; les trois copies ne doivent pas recevoir mécaniquement la même problématique sous trois variantes.

### Point de publication

La PR 395 dispose d'un Deploy Preview Netlify déclaré prêt. Le contrôle navigateur Playwright sur les largeurs 390, 768 et 1280 px est encore en cours au moment de cet addendum. La PR reste ouverte et non fusionnée ; les trois copies révisées ne sont donc pas encore en production. Les PR distinctes 393 (exercice) et 394 (Verlaine) ne sont pas incluses dans cette livraison et nécessiteront leur propre validation avant publication.


## Addendum — réécriture effective des trois problématiques et des passages

Les trois fichiers sources ont été modifiés sur la branche de la PR 395. Les problématiques sont désormais inscrites dans les introductions et dans les fiches de préparation :

- **Le rire peut tout atteindre** : « Peut-on rire de tout sans faire de tout une cible ? » La copie distingue explicitement la liberté des sujets abordables et la transformation de toute personne en cible.
- **D’où rit-on ?** : « Peut-on rire de tout sans s’excepter soi-même du ridicule ? » L’introduction annonce la difficulté du rieur qui appartient au monde qu’il juge. La partie II distingue désormais explicitement Bergson (rire qui corrige les conduites) et Bakhtine (rire carnavalesque qui renverse aussi la hiérarchie et inclut les rieurs), puis explique les trois places de Freud : auteur, cible, tiers auditeur. Le rire du groupe n’est plus présenté comme une preuve de justice.
- **Universalité du rire** : « Si tout devient risible, qu’est-ce qui nous fera encore rire ? » La question est reliée au sujet dès l’introduction par le problème du contraste qui rend le rire possible.

Les catégories « rire long » et « rire court » ont été supprimées des éléments de préparation actifs ; la copie formule la distinction de Rosset en termes explicites : ironie qui détruit au nom de principes qui subsistent, humour qui ne propose pas de valeur de remplacement. L’expression « sourire exterminateur » n’est plus utilisée comme catégorie explicative dans les copies : le texte explique concrètement que le sourire chez Cioran accompagne la perte du goût des choses et de la vie, en s’appuyant sur « la passion de la saveur ».

Dans **Universalité du rire**, le passage des moufles de *La Plâtrière* a été remplacé en III.2 par une paraphrase de la scène de la bouteille urinale dans *Le Neveu de Wittgenstein*. Le ressort est explicité : bruit répété, consignes répétées, irritation du narrateur qui devient elle-même répétitive et retourne le ridicule contre celui qui juge. Aucune phrase n’est mise entre guillemets ; la page française n’est pas inventée. La notice bibliographique signale que la page 23 renvoie à l’édition allemande et que la pagination de Jean-Claude Hémery reste à vérifier.

Ces modifications sont enregistrées dans les trois sources JSON et non plus seulement dans le présent rapport. Elles doivent encore passer les contrôles de génération, pédagogiques, HTML, SEO et navigateur avant fusion et publication.

### Correctifs issus du premier passage des audits

Le premier audit global a signalé plusieurs incohérences créées par la réécriture : question intermédiaire en trop dans deux introductions, fin de conclusion de la première copie qui n'était plus interrogative, paragraphe II.3 de « D'où rit-on ? » différent de son énoncé de contrôle, et anciennes notices de citations encore présentes après remplacement du passage de *La Plâtrière*. Ces points ont été corrigés dans les trois JSON. La citation de Bergson « une espèce de geste social » a été rétablie dans sa forme exacte. Les notices devenues sans objet sur Deleuze et *La Plâtrière* ont été retirées de la copie où la scène des moufles a été remplacée. Le contrôle doit être relancé sur le dernier commit.


## Addendum — précision de la lecture de Pascal

Dans la copie « D’où rit-on ? », le passage de Pascal a été resserré et replacé dans son contexte. La formule « Se moquer de la philosophie, c’est vraiment philosopher » appartient au fragment « Géométrie-Finesse » (*Pensées*, Lafuma 513 ; Brunschvicg 4 ; Sellier 671). Elle suit les remarques sur la vraie éloquence, la vraie morale, la morale du jugement et la distinction entre finesse et géométrie. La copie ne l’interprète donc ni comme un rejet de la philosophie ni comme une simple invitation à ridiculiser les philosophes : le rire met à l’épreuve le savoir qui s’enferme dans ses règles et son prestige, au nom d’un jugement capable de revenir au réel. La répétition de la citation dans deux sous-parties a été supprimée ; Pascal intervient désormais une seule fois, dans la sous-partie consacrée au retournement du jugement contre le rieur et le philosophe.


## Addendum — III.3 de « D’où rit-on ? » : préciser ce que Nietzsche fait mourir

La sous-partie III.3 de `rire-de-tout-point-de-vue.json` a été réécrite après contrôle du texte de Nietzsche et lecture de *Logique du pire* dans la bibliothèque.

- **Correction philologique :** la formule « Ce n’est pas par la colère, mais par le rire que l’on tue » vient de la partie I, « De la lecture et de l’écriture » (*Von Lesen und Schreiben*), où elle est immédiatement suivie de l’appel à tuer « l’esprit de pesanteur ». Dans la partie IV, « La fête de l’âne », l’homme le plus hideux la rappelle à Zarathoustra. Il ne faut donc pas attribuer son origine à la seule scène de la fête de l’âne.
- **Analyse de situation :** le verbe « tuer » ne désigne pas ici le meurtre d’une personne. Son complément est l’esprit de pesanteur : le sérieux qui fait tomber les choses, alourdit l’existence et s’oppose à la danse. Dans « Le Réveil » (IV), un autre épisode met en scène les anciens dieux qui meurent de rire lorsqu’un dieu jaloux proclame qu’il est le seul. Le rire y défait la prétention à l’exclusivité divine. Ces deux scènes rendent visibles des cibles déterminées : la pesanteur et l’autorité qui refuse tout partage.
- **Opération argumentative :** Rosset permet de passer de l’exemple à un critère. Dans *Logique du pire*, « Pratique du pire », p. 474-475, le rire ironique détruit une cible au nom d’un principe qui demeure (faire apparaître le grotesque au nom du raisonnable) ; le rire exterminateur, développé p. 478-480, détruit sans justification ni compensation et peut emporter jusqu’au critère qui permettrait de juger la destruction. La copie ne confond plus ces deux gestes.
- **Conclusion locale :** l’autodérision et l’acceptation d’être risible ne suffisent pas à rendre le rire juste. Il faut encore pouvoir répondre de sa cible, de la raison de l’attaque et de ce qu’elle laisse debout.

La notice de Nietzsche a été corrigée et une notice de Rosset ajoutée. Le total de références de cette copie passe de huit à neuf. Le passage de Cioran a été retiré de cette sous-partie : son « sourire » et la « passion de la saveur » ne suffisaient pas à soutenir une théorie du rire. Cette suppression ne tranche pas la valeur de Cioran ailleurs ; elle évite seulement de lui faire jouer ici un rôle démonstratif qu’on ne peut établir à partir du passage mobilisé.

Cette modification est enregistrée sur la branche de la PR 395 ; elle n’est ni fusionnée ni publiée. Les contrôles doivent être relancés sur le nouveau commit.


## Addendum — I.2 et I.3 de « D’où rit-on ? » : rendre les opérations lisibles

Les deux paragraphes ont été réécrits dans `rire-de-tout-point-de-vue.json`. Le défaut n'était pas seulement stylistique : les références étaient juxtaposées sans que le lecteur voie assez nettement le déplacement accompli par chacune.

- **I.2 — Spinoza : distinction affective.** La dérision est rapportée à la haine et au mépris ; le rire et le badinage modérés à la joie. La conséquence est limitée : rire dirigé vers quelqu'un ne signifie pas automatiquement hostilité.
- **I.2 — Schopenhauer : déplacement du lieu du comique.** Le décalage n'est plus nécessairement situé dans une victime ou dans son défaut, mais dans la discordance soudaine entre l'intuition et le concept abstrait sous lequel nous avions rangé ce que nous percevons. Le sujet du rire peut ainsi découvrir l'insuffisance de son propre classement.
- **I.3 — Aristote : distinction des usages.** L'homme enjoué et le bouffon ne se distinguent pas par leur degré de supériorité, mais par la mesure et la convenance de leurs plaisanteries. Le bouffon cherche le rire sans égard suffisant à la situation.
- **I.3 — Shaftesbury : déplacement du tact vers l'épreuve critique.** Le ridicule ne sert pas seulement à amuser ; il peut éprouver une prétention et révéler si elle résiste à l'examen.
- **Correction logique :** l'ancienne conclusion (« celui qui saurait tout ne serait plus surpris » ; « la recherche systématique du risible risque d'abolir l'écart ») allait au-delà de ce que ces références établissent. Elle a été retirée. Aristote et Shaftesbury ne démontrent pas que la recherche du rire abolit nécessairement la surprise.

Les titres des deux sous-parties ont été remplacés afin d'annoncer l'opération réellement accomplie : « Déplacer le comique de la cible vers notre manière de comprendre » ; « Distinguer le rire automatique du rire qui met à l'épreuve ».

La révision est enregistrée sur la branche de la PR 395 ; elle n'est pas fusionnée ni publiée.


## Addendum — Deleuze : distinguer le tragique, le comique de répétition et le rire affirmatif (26 décembre 2026)

La relecture a révélé un défaut conceptuel : le mot « tragique » apparaissait dans la copie sans que son rapport au rire soit reconstruit. Deux usages de Deleuze doivent être distingués, et ne pas être rabattus l'un sur l'autre.

### 1. *Nietzsche et la philosophie* : pourquoi le rire peut être tragique

Dans le chapitre I, § 8 (« L'essence du tragique »), Deleuze explique que le tragique nietzschéen n'est ni la souffrance prise isolément, ni sa compensation, sa sublimation ou sa justification morale. Il désigne la joie de l'affirmation multiple : affirmer la vie jusque dans ce qui fait souffrir, sans faire de la souffrance une accusation contre la vie. Au chapitre IV, § 13 (« Dionysos et Zarathoustra »), Deleuze associe explicitement le rire à une puissance affirmative : le rire transmue la souffrance en joie et affirme le multiple.

**Conséquence pour les copies :** le rire tragique n'est pas le rire aux dépens d'une victime, ni le rire qui nie la douleur. Il ne consiste pas à prendre de la hauteur pour oublier le malheur ; il transforme le rapport à ce qui arrive sans prétendre que cela n'arrive pas. Cette précision a été ajoutée à III.1 de *Peut-on rire de tout ?* et à III.3 de *D'où rit-on ?*.

### 2. *Différence et répétition* : pourquoi la répétition peut être comique ou tragique

Dans le chapitre II, Deleuze distingue le comique et le tragique de répétition selon la nature du savoir que le personnage ne parvient pas à reconnaître : savoir ordinaire et immédiat dans le comique, savoir terrible et énigmatique dans le tragique. Le personnage met en acte ce qu'il ne sait pas qu'il sait. L'analyse deleuzienne porte sur la répétition théâtrale ; son emploi pour Bernhard doit donc rester une analogie explicitement contrôlée, et non une attribution à Deleuze d'une analyse de *Le Neveu de Wittgenstein*.

**Conséquence pour la copie :** dans la scène de la bouteille urinaire, le voisin répète son geste, mais le narrateur répète surtout ses remontrances. Il ne reconnaît pas que son irritation reproduit l'obstination qu'il reproche à l'autre. Le comique vient de ce savoir ordinaire déjà disponible mais non intégré. Le contexte de maladie, d'amitié et de mort ne devient pas pour autant une farce : le ridicule quotidien coexiste avec le tragique de la situation.

### 3. Ne pas confondre Deleuze et Rosset

Le « tragique » de Deleuze, lecteur de Nietzsche, nomme la joie affirmative du multiple. L'« approbation tragique » chez Rosset désigne l'assentiment au réel jusque dans son hasard, sans recours à un ordre moral ou à une justification supérieure. Les deux pensées se rencontrent dans leur refus de racheter la vie par le négatif, mais leurs concepts ne sont pas interchangeables. Chez Rosset, le plaisir du rire est l'indice sensible d'une approbation possible, non sa preuve ni son accomplissement. Cette distinction a été introduite dans III.3 de *Universalité du rire*.

### Contrôle philologique et limite

Les passages de *Nietzsche et la philosophie* ont été contrôlés dans l'exemplaire numérique de la bibliothèque : chapitre I, § 8, et chapitre IV, § 13. Le passage de *Différence et répétition* a été contrôlé dans le chapitre II ; aucun numéro de page n'est avancé tant que la pagination de l'édition consultée n'a pas été vérifiée. Les citations courtes sont distinguées des paraphrases et l'application de la théorie théâtrale de Deleuze à Bernhard est signalée comme analogique.

Les trois JSON concernés ont été modifiés dans la branche de la PR #395. Ces modifications ne sont ni fusionnées ni publiées ; les contrôles doivent être relancés sur le nouveau commit.


### Précision complémentaire — Rosset, l'approbation et les Grandes Dionysies

La lecture directe de *Logique du pire*, p. 480, impose une précision supplémentaire. Rosset écrit que l'approbation tragique n'est pas « rire de la mort », mais « fête devant la mort ». Il rapporte cette approbation aux Grandes Dionysies, où se rejoignent le culte des morts et celui de Dionysos, dieu du vin et de l'ivresse : les jeux de la vie, de la mort et du hasard y sont célébrés ensemble. Il faut donc distinguer trois niveaux : le rire exterminateur, dont le plaisir est seulement l'indice d'une approbation possible ; l'approbation tragique elle-même, qui est une fête devant la mort ; et, chez Deleuze lisant Nietzsche, le tragique comme joie affirmative du multiple, dont le rire est une puissance de transmutation. Le rapprochement est philosophiquement fécond, mais les trois niveaux ne sont pas synonymes.

La copie *Universalité du rire*, III.3, a été resserrée autour de cette articulation. La formule de Rosset « fête devant la mort » est ajoutée comme citation brève et référencée à la page 480. Le lien avec les Grandes Dionysies est désormais explicité ; il ne s'agit pas de rire des morts ni de réduire le tragique à une tonalité joyeuse.


## Addendum — reprise de fond : Deleuze, tragique et comique de répétition (26 décembre 2026)

La première intégration de Deleuze nommait correctement la « joie du multiple », mais n'en tirait pas assez les conséquences pour l'analyse du rire. Elle risquait de faire du mot « tragique » une tonalité noble accolée à la souffrance. Les trois copies ont été reprises.

### 1. *Peut-on rire de tout ?* — ne pas confondre rire de la souffrance et rire qui affirme

Dans *Nietzsche et la philosophie*, chap. I, § 8, Deleuze précise que le tragique n'est ni l'angoisse, ni la nostalgie d'une unité perdue, ni la sublimation ou la compensation de la douleur : il est « la joie du multiple », la joie plurielle de l'affirmation. Au chap. IV, § 13, le rire est rapporté à cette puissance affirmative. La copie distingue donc désormais :
- Freud : le mot d'esprit du condamné ne nie pas la mort ; il modifie son rapport à la situation.
- Roustang : le rire de soi réduit la prétention du sujet qui se croyait maître.
- Nietzsche lu par Deleuze : l'affirmation ne se place pas au-dessus de la souffrance pour la juger ; elle empêche que celle-ci devienne une condamnation de l'existence.

Conséquence logique : cela ne justifie pas toute plaisanterie et surtout pas le rire aux dépens des personnes qui souffrent. La distinction entre rire « de » quelqu'un et rire comme puissance affirmative est désormais explicitée.

### 2. *D'où rit-on ?* — le rire comme défaite du point de vue unique

La copie précise le complément du verbe « tuer » chez Nietzsche : « l'esprit de pesanteur », non une personne. La « joie du multiple » chez Deleuze n'est pas une gaieté décorative : elle signifie que l'affirmation ne dépend pas d'un point de vue unique qui prétendrait juger et ordonner le tout. La scène du « Réveil » dans *Zarathoustra*, où les anciens dieux rient de celui qui prétend être le seul, donne une forme narrative à l'effondrement de cette prétention. Le rire ne vient pas d'un tribunal extérieur ; il surgit de la pluralité même qu'une autorité voudrait abolir. Rosset reste distinct : sa différence entre ironie et rire exterminateur concerne la présence ou l'absence de principes qui justifient la destruction.

### 3. *Universalité du rire* — ne pas confondre comique de répétition et tragique de répétition

La vérification directe de *Différence et répétition*, chap. II, impose une correction plus importante que la simple mention d'une analogie. Deleuze explique que le héros répète parce qu'il est séparé d'un savoir qui agit en lui sans être reconnu. Le comique et le tragique ne se distinguent pas parce que l'un serait léger et l'autre douloureux, mais par la nature du savoir non reconnu : savoir naturel, immédiat et ordinaire dans le comique ; savoir terrible et énigmatique dans le tragique.

La scène de la bouteille urinaire dans *Le Neveu de Wittgenstein* relève, par analogie, du comique de répétition : le savoir en jeu est banal (comment éviter le bruit), et le narrateur répète ses remontrances sans reconnaître qu'il reproduit l'obstination qu'il reproche à son voisin. La maladie et la mort prochaine de Paul constituent l'horizon douloureux du récit ; elles ne suffisent pas à faire de cette scène un exemple de répétition tragique au sens technique de Deleuze. Cette limite est désormais écrite dans le paragraphe lui-même. L'application demeure analogique : Deleuze analyse la répétition théâtrale.

### 4. *Universalité du rire* — distinguer Deleuze et Rosset sans les juxtaposer

La conclusion distingue désormais :
- Rosset : l'approbation tragique comme « fête devant la mort », non comme rire de la mort ; le rire exterminateur n'en est que l'indice possible, non la preuve.
- Deleuze lisant Nietzsche : le tragique comme joie plurielle de l'affirmation ; le rire participe à cette puissance sans être une simple consolation de la souffrance.

Le point commun est le refus de faire de la souffrance une accusation contre l'existence. La différence doit rester visible : Rosset pense l'approbation du réel jusque dans son hasard ; Deleuze pense l'affirmation nietzschéenne du multiple. Deleuze n'est donc plus présenté comme celui qui « explique » la fête rossetienne.

### Contrôle effectué

- Les trois paragraphes de copie concernés ont été réécrits dans les trois JSON actifs.
- Les distinctions conceptuelles ont été contrôlées dans les exemplaires numériques de *Différence et répétition*, chap. II, et *Nietzsche et la philosophie*, chap. I, § 8 et chap. IV, § 13.
- Les citations courtes sont séparées des paraphrases ; aucune pagination non vérifiée n'a été ajoutée.
- Les applications à Bernhard sont explicitement qualifiées d'analogiques et leur limite est exposée.
- La syntaxe JSON et les contrôles V16, génération, HTML et navigateur doivent être relancés sur le nouveau head avant toute fusion.


## Addendum — distinguer ce que le rire détruit (26 décembre 2026)

Une nouvelle reprise a été effectuée à partir de l'objection selon laquelle les mots « tuer », « exterminateur » ou « tragique » ne doivent pas tenir lieu d'analyse.

- **Nietzsche** : dans *Ainsi parlait Zarathoustra*, I, « De la lecture et de l'écriture », le complément de « tuer » est l'« esprit de pesanteur ». Le rire défait une gravité qui présente ses valeurs comme intouchables ; il ne signifie pas la suppression d'une personne.
- **Baudelaire** : dans *De l'essence du rire*, section II, le rieur qui voit tomber autrui se dit implicitement : « moi, je ne tombe pas, moi, je marche droit ». Le rire révèle ici l'orgueil d'une supériorité imaginaire et l'illusion d'être soustrait à la condition commune. Ce mécanisme est distinct de la libération nietzschéenne.
- **Rosset** : dans *Logique du pire*, p. 179, l'exemple de l'orateur qui éternue au moment pathétique rend concret le renversement du finalisme : l'accident fait tomber la solennité et révèle le hasard sous l'ordre projeté. Le terme technique « rire exterminateur » ne désigne pas le meurtre d'une personne. P. 480, Rosset distingue le plaisir du rire de l'approbation tragique elle-même, dont il n'est que l'indice possible.
- **Bernhard** : dans *Extinction*, le portrait des sœurs est explicitement attribué à Thomas Bernhard et reste présenté comme une paraphrase. Le jugement absolu de Murau transforme chaque détail en preuve à charge ; son acharnement verbal devient à son tour risible. Dans *D'où rit-on ?*, la scène de l'exagération nomme également Bernhard et montre le retour de la formule sur Murau lui-même.
- **Deleuze** : dans *Universalité du rire*, le lien entre le comique et le tragique de répétition est rendu concret par la bouteille urinaire : le voisin répète son geste, le narrateur répète ses remontrances et reproduit ainsi l'obstination qu'il condamne. L'application de *Différence et répétition* à Bernhard demeure explicitement analogique. Le paragraphe final distingue en outre cette analyse du comique de répétition de la joie affirmative du multiple dans *Nietzsche et la philosophie*.

Le syntagme « sourire exterminateur » n'apparaît dans aucune des trois copies. Les termes techniques de Rosset ne sont conservés que là où leur sens est expliqué et leur portée limitée. Les modifications sont sur la branche de la PR #395 ; elles ne sont ni fusionnées ni publiées. Aucun nouveau contrôle CI n'est encore attaché au dernier head et la PR est signalée comme non fusionnable : il faut d'abord examiner le conflit avec la branche de base, puis relancer les contrôles complets.
