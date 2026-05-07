from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class AskRequest(BaseModel):
    question: str = Field(..., min_length=5)
    document_id: str

class Evidence(BaseModel):
    model_config = ConfigDict(extra="forbid")
    claim: str
    source: str
    page: int


class CreditRiskAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    answer: str
    key_risks: list[str]
    evidence: list[Evidence]
    missing_information: list[str]
    confidence: Literal["low", "medium", "high"]
    needs_human_review: bool 
    validation_warnings: list[str]

class UploadResponse(BaseModel):
    document_id: str
    filename: str
    chunks_created: int
    status: str