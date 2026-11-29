.PHONY: up down test api corpus corpus-validate

up:
	docker compose up --build -d

down:
	docker compose down

test:
	pytest -q

api:
	uvicorn tactiq.api.app:app --reload --host 0.0.0.0 --port 8000

corpus-validate:
	.\.venv\Scripts\python.exe data/scripts/validate_manifest.py

corpus:
	.\.venv\Scripts\python.exe data/scripts/download_corpus.py

ingest:
	.\.venv\Scripts\python.exe -m tactiq.ingestion.ingest
