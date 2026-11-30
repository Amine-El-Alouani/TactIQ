from fastapi.testclient import TestClient

from tactiq.api.app import app


client = TestClient(app)


def test_ask_returns_citations_for_accessible_content() -> None:
    response = client.post(
        "/ask",
        headers={"X-Role": "head_coach"},
        json={"question": "Que dit le corpus sur le 4-3-3 ?"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["answer_fr"]
    assert isinstance(body["citations"], list)


def test_ask_refuses_unknown_question_without_citations() -> None:
    response = client.post(
        "/ask",
        headers={"X-Role": "player"},
        json={"question": "Quelle recette utiliser pour réparer une imprimante quantique ?"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["citations"] == []
    assert "n'ai pas trouvé" in body["answer_fr"]


def test_ask_rejects_unknown_role() -> None:
    response = client.post(
        "/ask",
        headers={"X-Role": "administrator"},
        json={"question": "Parler du 4-3-3"},
    )

    assert response.status_code == 400
