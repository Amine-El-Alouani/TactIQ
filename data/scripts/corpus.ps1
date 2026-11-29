param(
    [ValidateSet("validate", "download")]
    [string]$Action = "validate"
)

$python = Join-Path $PSScriptRoot "..\..\.venv\Scripts\python.exe"
$python = [System.IO.Path]::GetFullPath($python)

if (-not (Test-Path $python)) {
    throw "Environnement .venv absent. Creez-le avec: python -m venv .venv"
}

switch ($Action) {
    "validate" {
        & $python "data/scripts/validate_manifest.py"
    }
    "download" {
        & $python "data/scripts/download_corpus.py"
    }
}

exit $LASTEXITCODE
