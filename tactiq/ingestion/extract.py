from pathlib import Path

import fitz
from bs4 import BeautifulSoup


def extract_markdown(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    return [(1, text)]


def extract_html(path: Path) -> list[tuple[int, str]]:
    html = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav"]):
        tag.decompose()
    text = soup.get_text("\n", strip=True)
    return [(1, text)]


def extract_pdf(path: Path) -> list[tuple[int, str]]:
    pages: list[tuple[int, str]] = []
    with fitz.open(path) as document:
        for page_number in range(document.page_count):
            text = document.load_page(page_number).get_text("text")
            pages.append((page_number + 1, text))
    return pages


def extract(path: Path) -> list[tuple[int, str]]:
    suffix = path.suffix.lower()
    if suffix == ".md":
        return extract_markdown(path)
    if suffix in {".html", ".htm"}:
        return extract_html(path)
    if suffix == ".pdf":
        return extract_pdf(path)
    raise ValueError(f"Format non pris en charge: {suffix}")
