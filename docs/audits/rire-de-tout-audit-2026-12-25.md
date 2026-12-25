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
