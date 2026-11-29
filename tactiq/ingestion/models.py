from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    doc_id: str
    title: str
    page: int
    section: str
    text: str
    min_role: str
    license: str
    language: str
    version: str
