import re
from collections.abc import Iterable

from tactiq.ingestion.models import Passage


def split_text(text: str, max_chars: int = 1200, overlap: int = 150) -> list[str]:
    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []

    chunks: list[str] = []
    start = 0
    while start < len(normalized):
        end = min(start + max_chars, len(normalized))
        chunks.append(normalized[start:end].strip())
        if end == len(normalized):
            break
        start = max(end - overlap, start + 1)
    return chunks


def make_passages(
    doc_id: str,
    title: str,
    page_texts: Iterable[tuple[int, str]],
    min_role: str,
    license_name: str,
    language: str,
    version: str,
) -> list[Passage]:
    passages: list[Passage] = []
    for page, text in page_texts:
        for chunk in split_text(text):
            passages.append(
                Passage(
                    doc_id=doc_id,
                    title=title,
                    page=page,
                    section="",
                    text=chunk,
                    min_role=min_role,
                    license=license_name,
                    language=language,
                    version=version,
                )
            )
    return passages
