from datetime import datetime

from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    category: str = Field(min_length=1)
    pages: int = Field(gt=0)


class Document(DocumentCreate):
    id: int = Field(gt=0)


class SummarizeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=12000)


class SummarizeResponse(BaseModel):
    answer: str
    input:str



class SummaryRecord(BaseModel):
    id: int
    original_text: str
    summary: str
    model_name: str
    created_at: datetime