# Projet économique

*Note de cadrage — 2 janvier 2027*

## Décision de rattachement

Le projet visant à rendre l'économie accessible au plus grand nombre est
rattaché à **Tracassin**. Il ne donnera pas lieu, à ce stade, à un dépôt
indépendant : Tracassin devient le projet du répertoire consacré aux outils
et contenus d'analyse économique.

L'objectif est de regrouper les développements, les ressources pédagogiques
et les outils de simulation dans un même projet, plutôt que de multiplier
les dépôts spécialisés.

## Périmètre et licences

Tracassin conserve sa licence **Apache 2.0** pour les éléments logiciels :
code, applications, outils, visualisations, graphiques générés et autres
composants techniques du projet. Les contributions logicielles doivent
rester compatibles avec cette licence et avec les notices du dépôt.

Le manuscrit pédagogique constitue une œuvre distincte. Il sera publié
**tous droits réservés** et ne sera pas placé sous licence Apache 2.0.
Il faudra maintenir une séparation explicite entre la licence du logiciel
et les droits attachés au manuscrit, même si les deux appartiennent au
même projet Tracassin. La présence du manuscrit dans le dépôt, ou sa
distribution avec l'application, devra respecter cette distinction et ne
pas laisser entendre que le texte est librement réutilisable au titre de
la licence du code.

## Intention

Rendre les mécanismes économiques compréhensibles par le plus grand nombre,
y compris par des personnes qui n'ont pas de formation en économie.

Il ne s'agit pas de réduire l'économie à quelques formules faciles ni de
produire une vulgarisation superficielle. L'ambition est de rendre la
complexité intelligible, sans renoncer à la rigueur, et de donner au lecteur
des moyens de comprendre les phénomènes économiques et de construire son
propre jugement.

## Parti pris pédagogique

Le projet doit privilégier l'efficacité de la transmission : une explication
est bonne si elle permet effectivement de comprendre un mécanisme. L'élégance
théorique ou mathématique ne doit pas devenir une fin en soi lorsqu'une
présentation plus simple sert mieux la compréhension.

Cette exigence de simplicité ne signifie pas simplisme. Les hypothèses,
les limites des modèles, les ordres de grandeur et les mécanismes sous-jacents
doivent rester visibles. La formalisation peut être introduite progressivement,
à partir de situations concrètes et d'exemples.

Une démarche inspirée de la physique et de la modélisation scientifique peut
servir de méthode : définir les variables, expliciter les hypothèses, étudier
les relations entre grandeurs, puis confronter les modèles aux observations.

## Écriture à plusieurs niveaux de lecture

Le manuscrit devra pouvoir être lu par des personnes ayant des formations
et des habitudes intellectuelles différentes : lecteurs sans formation
scientifique ou économique, lecteurs ayant une culture générale solide,
personnes issues de disciplines scientifiques, jusqu'aux lecteurs ayant
une formation spécialisée.

L'enjeu n'est pas d'écrire plusieurs livres juxtaposés, ni de diluer le
contenu pour viser un hypothétique lecteur moyen. Il faudra organiser
l'exposition de façon à rendre plusieurs niveaux de profondeur accessibles :
une première compréhension intuitive du phénomène, puis des explications
plus détaillées, des exemples quantitatifs et, lorsque cela apporte quelque
chose, une formalisation mathématique plus poussée.

Un lecteur non spécialiste doit pouvoir suivre le raisonnement principal
sans être bloqué par les développements avancés. Un lecteur scientifique
doit, de son côté, trouver suffisamment de précision, de cohérence et de
matière pour examiner les hypothèses et les modèles. Les notions, symboles,
unités et étapes de raisonnement devront être introduits explicitement.

## Travaux antérieurs à examiner

Avant de fixer le plan du manuscrit, il faudra étudier les textes déjà écrits
par l'auteur sur des questions économiques et sociologiques dans le recueil
de poèmes **Manifeste du Réveil**. Ce recueil n'est pas publié sur GitHub.
Il constitue une source de réflexion antérieure à relire : il pourra contenir
des intuitions, des analyses, des formulations ou des questions à reprendre,
à développer ou à discuter dans le cadre du projet économique.

Cette reprise ne devra pas être automatique : il faudra distinguer les
textes poétiques, les intuitions ou prises de position, et les propositions
qui peuvent être reformulées en hypothèses ou analyses argumentées.

## Trois dimensions envisagées

### 1. Comprendre

Un contenu pédagogique — potentiellement un manuscrit structuré — présente
les notions et mécanismes économiques, leurs relations et leurs limites.
Il s'adresse à des lecteurs non spécialistes sans présupposer une formation
économique préalable, tout en proposant des niveaux d'approfondissement.

### 2. Expérimenter

Des outils interactifs ou simulateurs permettent de modifier des paramètres,
de construire des situations et d'observer les conséquences des hypothèses
retenues. La simulation doit aider à raisonner, et non donner l'illusion
qu'un modèle représente parfaitement la réalité.

### 3. Observer

Les données historiques permettent d'examiner des phénomènes réels, de
comparer des évolutions et de confronter les explications aux observations.
Les sources, unités, définitions et limites des données doivent être explicites.

Ces trois dimensions constituent une orientation de travail, pas encore
une spécification fonctionnelle arrêtée.

## Présentation des données, graphiques et documents

Les visualisations et les graphiques devront respecter les règles de
présentation scientifique déjà établies dans le projet Tracassin et dans
ses documents de référence. Elles devront notamment rendre lisibles les
grandeurs représentées, les axes, les unités, les échelles, les légendes
et les conventions graphiques. Un graphique ne doit pas seulement être
esthétique : il doit permettre une lecture correcte des données et ne pas
induire une interprétation trompeuse.

Il faudra également reprendre et appliquer les règles de présentation des
données : provenance, définition des variables, unités, traitement éventuel,
période couverte, valeurs manquantes et limites de comparabilité. Les
graphiques, tableaux et données exportées devront rester compréhensibles
et exploitables indépendamment du contexte immédiat de leur affichage.

### PDF exploitables par des outils automatiques

Un travail antérieur a été réalisé dans un dossier local nommé **Raspberry** :
mise en place, sur un Raspberry Pi, d'un moteur léger et de modèles d'IA
locaux destinés à extraire et exploiter le contenu de fichiers PDF, notamment
le texte, les graphiques et les données qu'ils contiennent.

Il faudra retrouver ce dossier et étudier les règles qui en avaient été
déduites pour produire des PDF facilement analysables par des agents et des
moteurs légers. L'objectif est que les documents générés pour Tracassin
soient non seulement agréables à lire par un humain, mais aussi structurés
de façon à faciliter leur extraction, leur indexation et leur interprétation
automatiques.

Les recommandations précises ne sont pas encore retranscrites dans cette
note : elles devront être récupérées depuis le travail local Raspberry,
puis formalisées comme règles de production documentaire. Il faudra
notamment examiner la structure du texte, les titres, les métadonnées,
les polices, l'ordre de lecture, les tableaux, les légendes, les graphiques
et la disponibilité des données sous une forme exploitable. Il ne faut pas
considérer cette liste comme un substitut aux règles originales, qui restent
à retrouver et à vérifier.

À ce stade, aucun dépôt GitHub correspondant au dossier Raspberry n'a été
identifié. Il est donc considéré comme un travail local jusqu'à vérification.

## Place de Tracassin

Tracassin dispose déjà d'un socle d'analyse de séries historiques : cours de
l'or, de l'argent, du cuivre, du pétrole et du Bitcoin, comparaisons et ratios,
indicateurs, graphiques, import et export de données, ainsi que des contenus
d'aide sur les indicateurs.

Ces fonctions peuvent servir de point de départ à la dimension « Observer »
et, selon les besoins, à certains outils de la dimension « Expérimenter ».
Elles ne couvrent toutefois pas à elles seules l'ambition du projet
économique, qui est plus large que l'analyse de cours et des marchés.

Il faudra donc distinguer clairement :
- les outils d'analyse de séries déjà présents ;
- les futurs outils de simulation de mécanismes économiques ;
- les contenus pédagogiques qui expliquent les concepts et les modèles.

La réutilisation de briques existantes est à privilégier lorsqu'elle est
pertinente, sans forcer toutes les notions économiques dans le cadre actuel
de l'analyse financière.

## Principes à préserver

- Accessibilité au plus grand nombre, sans présupposé de spécialisation.
- Rigueur intellectuelle et transparence sur les hypothèses.
- Simplicité pédagogique, sans simplification abusive.
- Plusieurs niveaux de lecture, de l'intuition à l'approfondissement formel.
- Exemples concrets et données vérifiables.
- Distinction entre modèle, simulation et réalité observée.
- Sources, unités, définitions et limites documentées.
- Graphiques et données présentés selon des règles explicites.
- Documents conçus pour être lisibles par des humains et exploitables
  par des outils automatiques.
- Séparation nette entre licence Apache 2.0 du logiciel et droits réservés
  du manuscrit.
- Outils au service de la compréhension, et non l'inverse.

## Points restant à définir

Cette note fixe une intention et un rattachement, pas un plan de réalisation.
Restent notamment à préciser :
- le périmètre des sujets économiques à traiter ;
- le public visé et les prérequis éventuels ;
- le plan et le format du manuscrit ;
- les textes économiques et sociologiques pertinents de *Manifeste du Réveil* ;
- les premiers mécanismes à modéliser ;
- les besoins fonctionnels des simulateurs ;
- l'organisation de l'interface et des différentes parties de Tracassin ;
- les règles de présentation des graphiques et des données à appliquer
  au-delà des règles déjà présentes ;
- la récupération et la formalisation des règles PDF issues du dossier
  local Raspberry ;
- l'ordre de développement et les critères permettant d'évaluer la qualité
  pédagogique des explications.

Le projet pourra être précisé progressivement à partir de cas concrets et
de prototypes, sans figer prématurément son architecture.
