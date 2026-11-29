import csv
import json
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path


MANIFEST = Path("data/manifest/documents.csv")
OUTPUT = Path("data/raw")


def download_wikipedia(title: str, url: str) -> Path:
    encoded_title = urllib.parse.quote(
        urllib.parse.unquote(url.rsplit("/", 1)[-1]),
        safe="/",
    )
    rest_url = f"https://en.wikipedia.org/api/rest_v1/page/html/{encoded_title}"
    curl = shutil.which("curl.exe") or shutil.which("curl")

    if curl:
        completed = subprocess.run(
            [curl, "--fail", "--location", "--silent", "--show-error",
             "--retry", "3", "--retry-delay", "2",
             "--header", "User-Agent: TactIQ/0.1 (student research project)",
             rest_url],
            check=True,
            capture_output=True,
            timeout=60,
        )
        html = completed.stdout.decode("utf-8")
    else:
        request = urllib.request.Request(
            rest_url,
            headers={"User-Agent": "TactIQ/0.1 (student research project)"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            html = response.read().decode("utf-8")
    target = OUTPUT / "wikipedia" / f"{title}.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    return target


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    downloaded = 0
    failures: list[str] = []
    for row in rows:
        if row["download_kind"] == "wikipedia":
            try:
                target = download_wikipedia(row["title"], row["url"])
                print(f"Telecharge: {target}")
                downloaded += 1
                time.sleep(1)
            except (json.JSONDecodeError, subprocess.CalledProcessError,
                    urllib.error.URLError) as error:
                failures.append(f"{row['title']}: {error}")
        elif row["download_kind"] == "local":
            print(f"Local: {row['url']}")

    print(f"Corpus manifeste: {downloaded} sources externes telechargees")
    if failures:
        print("Sources externes non telechargees:")
        print("\n".join(f"- {failure}" for failure in failures))


if __name__ == "__main__":
    main()
