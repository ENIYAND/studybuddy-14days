"""One place to create the chat model, so later days reuse it."""
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads .env into environment variables

DEFAULT_MODEL = "openai/gpt-oss-120b"


def get_llm(temperature: float = 0.3, max_tokens: int = 1024) -> ChatGroq:
    """Return the StudyBuddy chat model."""
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")
    return ChatGroq(
        model=os.getenv("GROQ_MODEL") or DEFAULT_MODEL,
        temperature=temperature,
        max_tokens=max_tokens,
    )
