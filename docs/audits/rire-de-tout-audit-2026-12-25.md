# Audit éditorial et publication — « Peut-on rire de tout ? »

Date : 25 décembre 2026  
Dépôt : `timourdelemen-art/commentaire-plan`

## Copies contrôlées

| Version | Source | Texte de la copie | Références |
|---|---|---:|---:|
| Le rire peut tout atteindre | `rire-de-tout.json` | 1 129 mots | 5 |
| Trois points de vue | `rire-de-tout-point-de-vue.json` | 1 151 mots | 8 |
| Universalité du rire | `rire-de-tout-universalite.json` | 1 348 mots | 17 |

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

Le test navigateur de huit pages attendait encore 16 paragraphes pour six commentaires, alors que chacun en contient 13 : introduction, neuf sous-parties, deux transitions et conclusion. Les huit pages contrôlées ont maintenant des attentes cohérentes avec leur structure réelle (13 paragraphes chacune). Les nombres de fonctions restent inchangés (39 à 48 selon la page) ; pour Rimbaud, les 36 vers du poème et les trois onglets restent contrôlés. Aucune copie ni aucun poème n'a été modifié.

## Publication

Ce rapport constate l'audit éditorial et les corrections ci-dessus. Il ne déclare pas les contrôles CI réussis ni la mise en production accomplie : ces deux points doivent être confirmés par les workflows et le déploiement Netlify de cette branche, puis par la vérification des pages publiques.
