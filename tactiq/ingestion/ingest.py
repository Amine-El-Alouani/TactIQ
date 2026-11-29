import csv
import hashlib
from pathlib import Path

from tactiq.ingestion.chunk import make_passages
from tactiq.ingestion.extract import extract
from tactiq.ingestion.index import create_client, index_passages


MANIFEST = Path("data/manifest/documents.csv")
COLLECTION = "tactiq_documents"


def source_path(row: dict[str, str]) -> Path | None:
    if row["download_kind"] == "local":
        return Path(row["url"])
    if row["download_kind"] == "wikipedia":
        title = row["title"]
        return Path("data/raw/wikipedia") / f"{title}.html"
    return None


def run() -> tuple[int, int]:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    passages = []
    for row in rows:
        path = source_path(row)
        if path is None or not path.exists():
            continue
        doc_id = hashlib.sha256(row["title"].encode("utf-8")).hexdigest()[:16]
        page_texts = extract(path)
        passages.extend(
            make_passages(
                doc_id=doc_id,
                title=row["title"],
                page_texts=page_texts,
                min_role=row["min_role"],
                license_name=row["license"],
                language=row["language"],
                version=row["version"],
            )
        )

    client = create_client()
    indexed = index_passages(client, COLLECTION, passages)
    print(f"Documents lus: {len(rows)}")
    print(f"Passages indexes: {indexed}")
    return len(rows), indexed


if __name__ == "__main__":
    run()
