from fastapi import APIRouter
from app.api.schemas import SummarizeRequest, SummarizeResponse

router = APIRouter()


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/summarize", response_model=SummarizeResponse)
def summarize(payload: SummarizeRequest):
    fake_summary = payload.text[:100] + "..."
    return SummarizeResponse(summary=fake_summary)
