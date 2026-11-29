import csv
import sys
from pathlib import Path


MANIFEST = Path("data/manifest/documents.csv")
REQUIRED_COLUMNS = {
    "title",
    "url",
    "license",
    "license_url",
    "version",
    "language",
    "min_role",
    "storage_kind",
    "download_kind",
}
VALID_ROLES = {"player", "assistant_coach", "head_coach"}


def main() -> int:
    if not MANIFEST.exists():
        print(f"Manifest absent: {MANIFEST}", file=sys.stderr)
        return 1

    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            print(f"Colonnes manquantes: {sorted(missing)}", file=sys.stderr)
            return 1
        rows = list(reader)

    errors: list[str] = []
    for index, row in enumerate(rows, start=2):
        for column in REQUIRED_COLUMNS:
            if not row[column].strip():
                errors.append(f"Ligne {index}: {column} est vide")
        if row["min_role"] not in VALID_ROLES:
            errors.append(f"Ligne {index}: role invalide {row['min_role']}")
        if row["download_kind"] == "local":
            path = Path(row["url"])
            if not path.exists():
                errors.append(f"Ligne {index}: fichier local absent {path}")

    if len(rows) < 30:
        errors.append(f"Go/no-go: {len(rows)} documents, minimum requis 30")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(f"Manifest valide: {len(rows)} documents declares")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
