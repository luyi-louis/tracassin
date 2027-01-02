# Méthodologie de traçabilité des contributions humaines et de l'IA

*Annexe méthodologique — 2 janvier 2027*

## Objet

Tracassin est conçu dans le cadre d'un travail en tandem entre l'auteur
humain et des outils d'intelligence artificielle. La traçabilité doit
permettre de comprendre comment les contenus, les raisonnements, les choix
méthodologiques et les composants logiciels ont été élaborés.

Il ne s'agit ni de mesurer une proportion artificielle de contribution
humaine ou automatique, ni de prétendre reconstituer chaque interaction.
L'objectif est de conserver une information suffisamment précise pour
répondre, lorsque cela importe, aux questions suivantes :

- Qui a proposé l'idée, la question ou l'orientation ?
- Qui a construit ou développé le raisonnement ?
- Qui a rédigé la première version du texte ou produit le code ?
- Quelles transformations significatives ont été effectuées ?
- Qui a vérifié, discuté et validé le résultat ?
- Sur quelles sources, données ou démonstrations repose-t-il ?

La validation d'un contenu par l'auteur ne transforme pas rétroactivement
une rédaction générée par IA en rédaction humaine. Inversement, le fait
qu'un texte ou un programme soit généré par IA ne signifie pas que les
choix intellectuels, fonctionnels ou méthodologiques qui l'ont déterminé
proviennent de l'IA.

## Deux dimensions à ne pas confondre

### Origine rédactionnelle ou productive

Cette dimension décrit la production effective du texte, du code ou d'un
autre livrable.

| Code | Signification |
| --- | --- |
| `H` | Production ou rédaction directement humaine. |
| `D` | Dictée humaine transcrite par un outil, avec corrections limitées. |
| `E` | Édition assistée : matériau initial humain, puis corrigé, reformulé ou restructuré avec une IA. |
| `C` | Co-construction : production élaborée progressivement par échanges et transformations réciproques. |
| `G` | Génération initiale par IA, ensuite examinée, éventuellement corrigée ou adoptée par l'auteur. |

Ces catégories peuvent être combinées pour décrire une séquence de
transformations : par exemple `G → H` lorsqu'une proposition générée
par IA est ensuite substantiellement réécrite par l'auteur.

### Origine intellectuelle

Cette dimension décrit la provenance des idées et des décisions. Elle doit
être renseignée indépendamment de la catégorie rédactionnelle.

On pourra notamment distinguer :

- **Auteur** : idée, question, hypothèse, choix fonctionnel ou orientation
  proposés par l'auteur.
- **IA** : proposition ou piste initialement introduite par l'IA.
- **Partagée** : idée élaborée au cours d'un échange, sans attribution
  univoque pertinente.
- **Source externe** : idée, méthode ou résultat provenant d'un document,
  d'une publication, d'une donnée ou d'un tiers identifié.

Il est possible qu'un paragraphe soit entièrement rédigé par IA alors que
son idée, son angle et les choix qu'il formalise proviennent de l'auteur.
Il est également possible qu'une IA propose une hypothèse nouvelle que
l'auteur décide ensuite d'examiner ou d'adopter. Ces situations ne doivent
pas être confondues.

## Balises et métadonnées

La traçabilité doit rester proportionnée. Il n'est pas nécessaire d'ajouter
une étiquette à chaque phrase ni de conserver chaque prompt. Les balises
seront utilisées pour les documents, sections, fonctions ou composants
dont la provenance est importante pour comprendre le travail.

Pour les documents Markdown, une fiche de provenance peut être placée dans
les métadonnées YAML du document ou dans une courte rubrique dédiée. Pour
les sections longues, un bloc de provenance visible peut être ajouté au
début ou à la fin de la section.

Exemple de fiche :

```yaml
provenance:
  redaction: "G"
  origine_idee: "Auteur"
  construction_raisonnement: "Partagée"
  verification: "Auteur"
  statut: "À vérifier"
```

Les valeurs doivent décrire le cas réel ; cet exemple n'est pas une valeur
par défaut à recopier sans examen.

Pour une section, une notation lisible peut être employée :

> **Provenance** — Rédaction : IA (`G`). Origine de l'idée : auteur.
> Construction du raisonnement : partagée. Vérification : à documenter.

Dans le code, la provenance peut être indiquée dans le README du composant,
dans sa documentation ou, lorsque cela apporte une information utile,
dans un commentaire de code. Il faut éviter de multiplier les commentaires
qui encombreraient le code sans apporter de traçabilité réelle.

Les balises doivent distinguer au minimum :
- la production rédactionnelle ou technique ;
- l'origine de l'idée ou du choix ;
- l'état de vérification.

Une mention « généré par IA » ne suffit donc pas, à elle seule, à décrire
la contribution intellectuelle.

## Exemple initial : le projet Tracassin

L'état actuel de Tracassin fournit un premier cas d'application du protocole.
L'auteur indique que des contenus et des composants du projet ont été
générés par IA, tout en ayant lui-même formulé plusieurs orientations
structurantes, notamment :

- le format et les conventions de présentation des graphiques ;
- l'intégration du Bitcoin dans le périmètre d'analyse ;
- l'étude de ratios et de comparaisons entre séries ;
- le choix de mettre le code à disposition.

Ces éléments constituent à ce stade une déclaration de l'auteur sur la
genèse du projet. Ils ne constituent pas encore un audit fichier par
fichier. La provenance rédactionnelle ou technique exacte de chaque
composant devra être précisée progressivement, si cela devient utile.

La description d'un composant pourra donc indiquer, par exemple :

> **Rédaction / implémentation** : générée par IA (`G`).
> **Orientations fonctionnelles et méthodologiques** : proposées par
> l'auteur. **Vérification** : à documenter pour le composant concerné.

Cette formulation est volontairement générale : elle ne prétend pas que
toutes les lignes de code ont été vérifiées ni que toutes les décisions
ont déjà été recensées.

## Conservation des étapes significatives

Lorsque la provenance est importante, conserver autant que possible les
matériaux qui permettent de comprendre les transformations :

- pour une dictée : audio original si disponible, transcription brute,
  version corrigée et version retenue ;
- pour un texte : première version humaine ou IA lorsqu'elle éclaire
  substantiellement le processus, puis étapes de révision significatives ;
- pour un développement logiciel : proposition initiale, décisions
  d'architecture importantes, modifications et vérifications ;
- pour une idée ou une hypothèse : source, note ou discussion qui permet
  d'en retrouver l'origine.

Git conserve les versions et les changements de fichiers. Les messages de
commit peuvent expliciter les décisions importantes. Toutefois, l'historique
Git ne suffit pas à lui seul à établir l'origine intellectuelle d'une idée :
une annotation explicite est nécessaire lorsque cette distinction compte.

Il n'est pas demandé d'archiver systématiquement toutes les conversations,
tous les prompts ou toutes les sorties intermédiaires. La sélection doit
privilégier les étapes qui expliquent un choix, une transformation ou une
validation.

## Vérification et responsabilité

La génération ou la reformulation par IA ne constitue pas une vérification.
Les références, calculs, données, unités, démonstrations et interprétations
doivent être contrôlés selon leur nature.

Le statut de vérification peut être indiqué avec des termes simples :
**à vérifier**, **vérifié**, **partiellement vérifié** ou **non vérifiable
en l'état**, en précisant si nécessaire ce qui a été contrôlé.

L'auteur demeure responsable du contenu final, des arguments, des références,
des résultats et des choix de publication. Les propositions de l'IA doivent
être discutées et évaluées, et non considérées comme des sources faisant
autorité.

## Déclaration méthodologique dans le manuscrit

Le manuscrit pourra comporter une déclaration expliquant que le travail a
été conçu et élaboré dans une collaboration suivie entre l'auteur et des
outils d'IA. Cette déclaration devra décrire concrètement les tâches
effectuées par l'IA — par exemple exploration et organisation du corpus,
cartographie des idées, discussion d'hypothèses, formalisation, génération
de code ou rédaction de certains passages — et les responsabilités
conservées par l'auteur.

La déclaration ne devra pas se réduire à un pourcentage de texte humain
ou généré. Elle devra renvoyer, lorsque cela est pertinent, aux conventions
de provenance utilisées dans les documents et les productions.

## Mise en œuvre progressive

Le protocole sera appliqué progressivement :

1. documenter les choix structurants déjà identifiés dans Tracassin ;
2. utiliser les métadonnées ou mentions de provenance pour les nouveaux
   documents et composants significatifs ;
3. conserver les étapes déterminantes dans Git et les documents de travail ;
4. compléter les attributions lorsque le corpus et les productions seront
   examinés plus précisément ;
5. réviser cette méthodologie si la pratique révèle des catégories
   insuffisantes ou ambiguës.

Cette annexe constitue un protocole de travail évolutif. Elle ne prétend
pas fournir une preuve technique exhaustive de chaque contribution.
