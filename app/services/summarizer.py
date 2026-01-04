from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def summarize_text(text: str) -> str:
    """
    Summarize input text using OpenAI Chat Completions.
    """
    response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a professional text summarizer. Produce concise, clear summaries."
            },
            {
                "role": "user",
                "content": text
            }
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content.strip()
