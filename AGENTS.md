# Règles pour les agents — Tracassin

Application HTML autonome d’analyse de cours. Dépôt **public** : tout ce qui est suivi par git est publié.

## Standard

Standard: project-standard/5

Niveau 1 : fiche `project.json`, `AGENTS.md` seul fichier de règles, `README.md`, `tests/run.py`, `sandbox/` et ses lots.
Précédence : sur la disposition (où va un fichier : scripts, rapports, lots, pages, outils, tests) le standard
l’emporte ; sur tout le reste, le texte le plus strict l’emporte. Les règles globales de l’utilisateur
s’appliquent à tous les projets.

Deux écarts voulus :

- `sandbox/` est ignoré par git : le dépôt est relié à un distant public.
- `empaquetage/` reste à la racine : la console d’empaquetage y lance la recette. Il part avec elle, pas avant.

Racine fermée : `AGENTS.md`, `README.md`, `LICENSE`, `NOTICE`, `project.json`, `.gitignore`, et des dossiers.
Licence : Apache 2.0 ; `docs/studies/tex/` et son PDF, CC BY-SA 4.0.

## La page

- `src/Tracassin.html` porte tout : style, code, textes, données. Aucune ressource distante, aucun `<script src>`.
- Trois zones sont écrites par les outils, jamais à la main :
  - cours : `src/data/mises_a_jour/historique_complet.json` → `tools/integrer_cours.py` ;
  - textes : `src/locales/*.json`, trois langues ensemble → `tools/integrer_traductions.py` ;
  - version : `PRODUCT_VERSION` de `empaquetage/build-tracassin-appimage.sh`, seule source → `tools/integrer_version.py`.
- `src/actualiser_cours.py` cherche la page à côté de lui : l’AppImage les range dans le même dossier.
- L’application s’appelait Observatoire jusqu’à la 0.5.0. Gardent l’ancien nom, à ne pas renommer (réglages et collectes déjà
  enregistrés) : les clés du navigateur `observatoire.theme`, `.language`, `.history.v1`, `.side`, `.tour`, le format
  `observatoire-insee-v1` et l’en-tête `X-Observatoire`. Les documents des versions passées aussi.

## Le style

- Modèle : le hub de design-to-test (jetons, barre latérale de 232 px repliable à 48, cartes, tableaux). Couleurs par les
  jetons de `:root`, jamais en dur.
- Graphes : figures scientifiques (cadre fermé, unités, courbe seule noire). Les SVG exportés gardent la palette claire.
- Mise en page selon la largeur du contenu (`@container`), pas de la fenêtre.
- Visite guidée (`TOUR`, fin du script) : chaque étape lit ses chiffres dans la page ; un bouton renommé ou déplacé se vérifie par
  `tests/tour.browser.cjs`.
- Chaque série ouverte a sa vue d’ensemble : une mesure ajoutée à l’une s’ajoute à l’autre.

## Les données

- Publiques et sourcées seulement. Une donnée privée va dans `private/`, ignoré par git.
- Les collectes datées et les historiques anciens ne sont jamais réécrits.

## Avant de livrer

1. `python3 -B tests/run.py` : rien en échec ; dire ce qui est sauté.
2. `python3 -B tools/build-index.py --check` et `python3 -B tools/usb.py --check`.
3. Version relevée dans la recette, recopiée dans la page ; checklist `docs/checklist/checklist-test-v<version>.html` ;
   diaporama refait par `tools/build-tutorial.py` (Playwright), son lien dans le README.
   Captures du README refaites par `tools/take-screenshots.py`, regardées une par une.
4. `git add` fichier par fichier. Aucun envoi sans demande de l’utilisateur.
