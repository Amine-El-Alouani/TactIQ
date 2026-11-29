import csv
from pathlib import Path


MANIFEST = Path("data/manifest/documents.csv")
VALID_ROLES = {"player", "assistant_coach", "head_coach"}


def test_manifest_has_minimum_document_count() -> None:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) >= 30


def test_manifest_roles_and_local_files() -> None:
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    for row in rows:
        assert row["title"]
        assert row["license"]
        assert row["license_url"]
        assert row["min_role"] in VALID_ROLES
        if row["download_kind"] == "local":
            assert Path(row["url"]).exists()
