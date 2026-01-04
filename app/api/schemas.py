from pydantic import BaseModel, Field


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=10)


class SummarizeResponse(BaseModel):
    summary: str
