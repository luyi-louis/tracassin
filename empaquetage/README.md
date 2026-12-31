# AppImage Linux

Un seul fichier, sans installation ni droits administrateur : une fenêtre
NW.js qui affiche `src/Tracassin.html`.

```bash
./empaquetage/build-tracassin-appimage.sh             # → empaquetage/dist/Tracassin-v0.6.2-x86_64.AppImage
./empaquetage/build-tracassin-appimage.sh --install   # + entrée dans le menu des applications
./empaquetage/build-tracassin-appimage.sh --uninstall # retire l'entrée (garde les collectes)
```

`PRODUCT_VERSION=0.6.2` change la version du livrable, écrite dans le script
seulement ; `tools/integrer_version.py` la recopie dans la page. `NW_FLAVOR=sdk` construit une variante avec DevTools, nommée
`…-sdk-…`, qui sert uniquement aux vérifications automatiques.

## Ce que fait l'AppImage au lancement

1. Si `python3` (3.9 ou plus récent) est présent, elle démarre le collecteur
   INSEE local (`src/actualiser_cours.py --serve`) sur `127.0.0.1:8765`
   (8766 à 8769 si ce port est pris), puis la fenêtre ouvre la page servie par
   lui : le bouton **Rechercher les dernières données** fonctionne.
2. Les collectes sont écrites hors de l'image, qui est en lecture seule :
   `~/.local/share/tracassin/mises_a_jour/` (ou `$XDG_DATA_HOME/tracassin/`).
   Le premier lancement y copie l'historique embarqué ; chaque collecte s'y
   fusionne ensuite, comme dans le dépôt. Journal : `serveur.log`, à côté. Les collectes et les réglages
   d'Observatoire, l'ancien nom (jusqu'à la 0.5.0), sont copiés une fois ; l'original reste.
3. Sans `python3`, la fenêtre ouvre la copie embarquée hors ligne : historiques,
   calculs, exports et import d'une collecte JSON restent disponibles.
4. À la fermeture de la fenêtre, le collecteur s'arrête.

## Construction

Le script refuse de construire si `Tracassin.html` n'intègre pas la dernière
collecte (`tools/integrer_cours.py --check`), les traductions courantes ou la version.

NW.js v0.113.0, appimagetool et le runtime AppImage type-2 sont épinglés par empreinte
SHA-256. Ils sont téléchargés une fois dans `empaquetage/cache/`, ou lus dans
`$SHARED_PACKAGING/cache` si cette variable désigne un cache existant (des liens
symboliques posés dans `empaquetage/cache/` font aussi l’affaire). Les livrables
vont dans `empaquetage/dist/`. Ces deux dossiers sont ignorés par git.

Un poste sans FUSE refuse de monter une AppImage : `sudo apt install libfuse2`.
