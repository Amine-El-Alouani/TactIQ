from qdrant_client import QdrantClient
from qdrant_client.http import models

from tactiq.ingestion.models import Passage


VECTOR_SIZE = 384
COLLECTION = "tactiq_documents"


def hash_embedding(text: str) -> list[float]:
    values = [0.0] * VECTOR_SIZE
    for token in text.lower().split():
        digest = __import__("hashlib").sha256(token.encode("utf-8")).digest()
        index = int.from_bytes(digest[:4], "little") % VECTOR_SIZE
        values[index] += 1.0
    norm = sum(value * value for value in values) ** 0.5
    return [value / norm for value in values] if norm else values


def role_level(role: str) -> int:
    return {"player": 1, "assistant_coach": 2, "head_coach": 3}[role]


def create_client() -> QdrantClient:
    return QdrantClient(":memory:")


def index_passages(client: QdrantClient, collection: str, passages: list[Passage]) -> int:
    client.recreate_collection(
        collection_name=collection,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE,
        ),
    )
    points = []
    for index, passage in enumerate(passages):
        points.append(
            models.PointStruct(
                id=index,
                vector=hash_embedding(passage.text),
                payload={
                    "doc_id": passage.doc_id,
                    "title": passage.title,
                    "page": passage.page,
                    "section": passage.section,
                    "min_role": passage.min_role,
                    "min_role_level": role_level(passage.min_role),
                    "license": passage.license,
                    "language": passage.language,
                    "version": passage.version,
                    "text": passage.text,
                },
            )
        )
    client.upsert(collection_name=collection, points=points)
    return len(points)


def search_passages(
    client: QdrantClient,
    collection: str,
    query: str,
    user_role: str,
    limit: int = 5,
) -> list[dict]:
    user_level = role_level(user_role)
    result = client.search(
        collection_name=collection,
        query_vector=hash_embedding(query),
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="min_role_level",
                    range=models.Range(lte=user_level),
                )
            ]
        ),
        limit=limit,
    )
    return [
        {
            **(point.payload or {}),
            "_score": float(point.score),
        }
        for point in result
    ]
