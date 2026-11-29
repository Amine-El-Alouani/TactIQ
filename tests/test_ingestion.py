from tactiq.ingestion.chunk import make_passages, split_text
from tactiq.ingestion.index import (
    create_client,
    hash_embedding,
    index_passages,
    role_level,
    search_passages,
)
from tactiq.ingestion.models import Passage


def test_split_text_is_bounded_and_ordered() -> None:
    text = "formation " * 300
    chunks = split_text(text, max_chars=300, overlap=30)

    assert chunks
    assert all(len(chunk) <= 300 for chunk in chunks)
    assert chunks[0].startswith("formation")


def test_passages_keep_metadata_and_page() -> None:
    passages = make_passages(
        doc_id="doc-1",
        title="Fiche test",
        page_texts=[(4, "Une tactique defensive.")],
        min_role="head_coach",
        license_name="Copyright equipe",
        language="fr",
        version="1.0",
    )

    assert len(passages) == 1
    assert passages[0].page == 4
    assert passages[0].min_role == "head_coach"


def test_role_levels_and_embedding() -> None:
    assert role_level("player") == 1
    assert role_level("assistant_coach") == 2
    assert role_level("head_coach") == 3
    assert len(hash_embedding("4-3-3 pressing")) == 384


def test_role_filter_excludes_staff_passages() -> None:
    client = create_client()
    passages = [
        Passage("public", "Public", 1, "", "4-4-2", "player", "", "fr", "1"),
        Passage("staff", "Staff", 1, "", "secret staff tactics", "head_coach", "", "fr", "1"),
    ]

    index_passages(client, "test_roles", passages)
    player_results = search_passages(
        client,
        "test_roles",
        "staff tactics",
        "player",
        limit=5,
    )

    assert player_results
    assert all(result["min_role_level"] <= role_level("player") for result in player_results)
