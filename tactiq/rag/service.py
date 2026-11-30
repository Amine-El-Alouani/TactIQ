import csv
import hashlib
import re
from pathlib import Path

from qdrant_client import QdrantClient

from tactiq.ingestion.chunk import make_passages
from tactiq.ingestion.extract import extract
from tactiq.ingestion.index import (
    COLLECTION as INGESTION_COLLECTION,
    create_client,
    index_passages,
    search_passages,
)


MANIFEST = Path("data/manifest/documents.csv")
MIN_RELEVANCE_SCORE = 0.15


def load_rag_index() -> tuple[QdrantClient, str]:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    passages = []
    for row in rows:
        if row["download_kind"] == "local":
            path = Path(row["url"])
        else:
            path = Path("data/raw/wikipedia") / f"{row['title']}.html"
        if not path.exists():
            continue

        doc_id = hashlib.sha256(row["title"].encode("utf-8")).hexdigest()[:16]
        passages.extend(
            make_passages(
                doc_id=doc_id,
                title=row["title"],
                page_texts=extract(path),
                min_role=row["min_role"],
                license_name=row["license"],
                language=row["language"],
                version=row["version"],
            )
        )

    client = create_client()
    index_passages(client, INGESTION_COLLECTION, passages)
    return client, INGESTION_COLLECTION


def clean_quote(text: str, max_length: int = 300) -> str:
    quote = re.sub(r"\s+", " ", text).strip()
    return quote[:max_length]


def useful_terms(text: str) -> set[str]:
    normalized = re.sub(r"[^\w\-]+", " ", text.lower(), flags=re.UNICODE)
    stop_words = {
        "avec", "dans", "d'une", "d'un", "de", "des", "du", "elle", "est",
        "le", "les", "pour", "que", "quelle", "quel", "qui", "sur", "une",
        "comment", "dit", "corpus", "utiliser", "réparer",
    }
    return {
        term
        for term in normalized.split()
        if len(term) >= 3 and term not in stop_words
    }


def answer_question(
    client: QdrantClient,
    collection: str,
    question: str,
    user_role: str,
) -> dict:
    results = search_passages(
        client,
        collection,
        question,
        user_role,
        limit=5,
    )
    question_terms = useful_terms(question)
    relevant = [
        result
        for result in results
        if result["_score"] >= MIN_RELEVANCE_SCORE
        and len(question_terms & useful_terms(result["text"])) >= 1
    ]

    if not relevant:
        return {
            "answer_fr": "Je n'ai pas trouvé de passage suffisamment pertinent dans les documents accessibles pour répondre avec certitude.",
            "citations": [],
            "uncertainty_note": "Réponse refusée faute de contexte vérifiable.",
        }

    citations = [
        {
            "doc_id": result["doc_id"],
            "title": result["title"],
            "page": int(result["page"]),
            "quote": clean_quote(result["text"]),
        }
        for result in relevant[:3]
    ]

    answer = "Selon les passages récupérés, " + (
        " ".join(citation["quote"].rstrip(". ")[:220] for citation in citations)
        + "."
    )
    answer = re.sub(r"\.{2,}", ".", answer)

    return {
        "answer_fr": answer,
        "citations": citations,
        "uncertainty_note": "Cette synthèse reste limitée aux documents retrouvés et ne constitue pas une décision tactique garantie.",
    }
