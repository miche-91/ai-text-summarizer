from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="AI Text Summarizer")

app.include_router(router)
