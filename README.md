# Tracassin

*Observatoire jusqu’à la version 0.5.0.* Tracassin est un des noms français du nain de Grimm, celui qui file la paille en or
et dont il faut deviner le nom.

Application HTML autonome : historiques de l’or, de l’argent, du cuivre, du pétrole et du bitcoin, ratio entre deux
d’entre eux, indicateurs et graphes scientifiques. Hors ligne, sans installation. Français, anglais, russe ; thème
clair ou sombre.

![L’or depuis 1990 : cours et moyennes, RSI, volatilité](docs/studies/screenshots/analyse-or.png)

| Ratio libre entre deux séries | Thème sombre |
|---|---|
| ![Ratio or / argent](docs/studies/screenshots/ratio-or-argent.png) | ![Le bitcoin, thème sombre](docs/studies/screenshots/theme-sombre.png) |

![Vue d’ensemble des 13 séries](docs/studies/screenshots/vue-ensemble.png)

## Lancer

Aucun lanceur (« no launcher ») : la page s’ouvre telle quelle.

- **Navigateur** : [télécharger le projet](https://github.com/luyi-louis/tracassin/archive/refs/heads/main.zip),
  décompresser, ouvrir [src/Tracassin.html](src/Tracassin.html).
- **Avec la collecte INSEE et Bitstamp** : `python3 src/actualiser_cours.py --serve`, puis <http://127.0.0.1:8765>.
- **Premier lancement** : une visite guidée s’ouvre ; elle se relance depuis la page Aide.
- **AppImage Linux** : `empaquetage/build-tracassin-appimage.sh` ([détails](empaquetage/README.md)).

[Tutoriel en diapositives](docs/studies/tutorial-v0.6.1.html), à télécharger puis ouvrir dans un navigateur.

## Contenu

- Séries annuelles : métaux dès 1900 (USGS), pétrole américain dès 1859 (EIA). Séries mensuelles : Banque mondiale dès
  1960, INSEE dès 1990, bitcoin dès 2011 (Bitstamp). Unités et définitions publiées, jamais mélangées.
- Vue d’ensemble de toutes les séries, triée et filtrée ; ratio libre entre deux séries, unité déduite.
- SMA, EMA, Bollinger, RSI, MACD, volatilité, drawdown ; une fiche d’aide par indicateur, un guide de calcul.
- Zoom synchronisé, export SVG et CSV, import CSV.

## Où sont les choses

- `src/` : la page, le collecteur, les textes ([langues](src/locales/README.md)) et les données publiques
  ([historiques anciens](src/data/historiques_anciens/README.md)) ; `Analyse_Stock.py`, le script d’origine.
- `tools/` : intégration des cours, des textes et de la version dans la page ; index de construction ;
  dossier USB ; diaporama du tutoriel ; captures d’écran de cette page.
- `docs/studies/` : [utilisation](docs/studies/LISEZMOI.md), [sources](docs/studies/SOURCES_ET_MISE_A_JOUR.md),
  [document LaTeX](docs/studies/tex/main.tex) et ses figures. `docs/checklist/` : essais à la main, par version.
- `empaquetage/` : recette de l’AppImage. `tests/` : essais. [AGENTS.md](AGENTS.md) : règles.
- [sandbox/START-HERE.md](sandbox/START-HERE.md) : état du projet pour les agents, sur le poste de travail seulement
  (hors de git : absent du téléchargement).

## Vérifier

`python3 -B tests/run.py` (Python 3 et Node.js ; les essais de page demandent aussi jsdom et Playwright).

## L’ensemble

Tracassin a été monté avec des agents de code, selon un manuel que j’ai écrit au fur et à mesure :
[*Conduite agentique*](https://github.com/luyi-louis/conduite-agentique), un livre gratuit. Le même manuel a servi à d’autres
projets, à disposition eux aussi : [la liste est là](https://github.com/luyi-louis/conduite-agentique#ce-quil-a-servi-à-faire).

## Citer

Toutes les versions : [doi.org/10.5281/zenodo.17408896](https://doi.org/10.5281/zenodo.17408896), sous l’ancien nom
jusqu’à la 0.5.0.

## Licence

Louis Tomczyk, [Apache 2.0](LICENSE) depuis la 0.6.1 ([NOTICE](NOTICE)) : utiliser, modifier, redistribuer, y compris dans un
produit, en gardant la licence et la notice. Le [document de cours](docs/studies/tex/main.tex) reste sous
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ; les données tierces gardent leur provenance et les
conditions de leurs fournisseurs.
