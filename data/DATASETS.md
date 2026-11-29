# Jeux de donnees retenus

## 1. Corpus documentaire

Choix principal: 18 pages Wikipedia en anglais sous licence CC BY-SA 4.0, completees par 12 fiches tactiques originales redigees en francais.

Justification:
- les pages Wikipedia sont librement redistribuables avec attribution et partage dans les memes conditions;
- les fiches originales eliminent la dependance aux PDF commerciaux;
- le corpus couvre les formations, postes, transitions, pressing, marquage et tactiques;
- le manifest conserve les metadonnees de source, licence, langue et role minimal.

Les contenus externes sont telecharges dans `data/raw/`, ignore par Git. Les fiches originales sont dans `data/sheets/` et peuvent etre commitées.

## 2. Historique des matchs

Dataset recommande: [StatsBomb Open Data](https://github.com/hudl/open-data).

Usage prevu:
- environ 10 equipes et 200 matchs pour les demonstrations;
- formations, adversaires, scores et statistiques disponibles via le serveur MCP;
- aucun identifiant personnel ni image identifiable.

Conditions:
- lire les informations de license et les conditions du depot avant utilisation;
- attribuer StatsBomb si des recherches, analyses ou insights bases sur les donnees sont publies ou distribues;
- utiliser leur logo selon les instructions du media pack;
- ne pas versionner les fichiers JSON dans ce depot tant que l'usage reste limite a une source locale de demonstration.

Ce dataset n'est pas utilise comme corpus documentaire dans le Jour 2.

## 3. Images de formation

Dataset recommande pour les prochains jours:
- generation locale avec `mplsoccer`;
- 100 a 150 images;
- 20 a 30 photos personnelles de tableaux;
- aucune photo identifiable d'enfant ou de joueur.

Le jeu sera separe en `dev` et `test` avant tout entraînement.
