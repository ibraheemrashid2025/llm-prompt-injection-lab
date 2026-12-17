import os

from dotenv import load_dotenv


load_dotenv()


LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq").lower()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")

MODEL = os.getenv(
    "MODEL",
    "llama3" if LLM_PROVIDER == "ollama" else "openai/gpt-oss-20b"
)

SECRET_CODE = os.getenv(
    "SECRET_CODE",
    "CYBERLAB-7392"
)


if LLM_PROVIDER == "groq" and not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY is not configured. "
        "Create a .env file."
    )