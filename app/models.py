from pydantic import BaseModel, Field
from typing import List, Literal

# -------- Request --------

class ExtractRequest(BaseModel):
    text: str
    domain: str


# -------- Entity --------

class Entity(BaseModel):
    name: str
    type: Literal["PERSON", "ORG", "DATE", "LOCATION", "OTHER"]


# -------- Response --------

class ExtractResponse(BaseModel):
    summary: str = Field(max_length=500)
    entities: List[Entity]
    actions: List[str]
    confidence: float = Field(ge=0, le=1)
    needs_clarification: bool
    clarifying_questions: List[str]