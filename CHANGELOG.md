# Journal des modifications

## Jour 1 - Squelette du projet

- Ajout de la structure Python 3.11 pour TactIQ.
- Ajout de FastAPI avec l'endpoint public `GET /health`.
- Ajout de la configuration Pydantic et des variables d'environnement.
- Ajout de Docker Compose pour l'API, PostgreSQL, Qdrant et MinIO.
- Ajout de Dockerfiles, Makefile, pytest et des dependances pinnees.
- Ajout du premier test automatisé de santé de l'API.

## Jour 2 - Corpus documentaire

- Ajout d'un manifeste de 30 documents avec licence, langue et niveau d'acces.
- Ajout de 18 sources Wikipedia CC BY-SA 4.0.
- Ajout de 12 fiches tactiques originales en francais.
- Ajout du script de validation du manifeste et du telechargeur Wikipedia.
- Ajout d'un choix documente pour StatsBomb Open Data comme source d'historique.
- Ajout des tests du manifeste.

## Jour 3 - Ingestion et indexation

- Ajout de l'extraction HTML, Markdown et PDF.
- Ajout du decoupage avec page et numero de document.
- Ajout du client Qdrant en memoire pour les tests locaux.
- Ajout des metadonnees de role, licence, langue et version sur chaque passage.
- Ajout du filtre Qdrant de niveau de role sur les recherches.

## Jour 4 - API RAG textuel

- Ajout du schema Pydantic pour les questions et citations.
- Ajout de POST /ask avec filtre de role.
- Ajout du refus hors contexte.
- Ajout d'une reponse francaise avec document, page et passage verifiable.
