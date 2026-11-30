from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


class Citation(BaseModel):
    doc_id: str
    title: str
    page: int
    quote: str = Field(max_length=300)


class AskResponse(BaseModel):
    answer_fr: str
    citations: list[Citation]
    uncertainty_note: str | None = None
