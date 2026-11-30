from fastapi import FastAPI, Header, HTTPException
from tactiq.core.config import settings
from tactiq.rag.models import AskRequest, AskResponse
from tactiq.rag.service import answer_question, load_rag_index


app = FastAPI(title=settings.app_name)
rag_client, rag_collection = load_rag_index()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(
    request: AskRequest,
    x_role: str = Header(default="player", alias="X-Role"),
) -> AskResponse:
    if x_role not in {"player", "assistant_coach", "head_coach"}:
        raise HTTPException(status_code=400, detail="Rôle invalide")

    result = answer_question(
        rag_client,
        rag_collection,
        request.question,
        x_role,
    )
    return AskResponse.model_validate(result)
