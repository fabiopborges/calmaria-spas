# src/llm.py — único ponto de chamada à API DeepSeek (compatível com o SDK da OpenAI)
import os

from dotenv import load_dotenv
from langfuse.openai import OpenAI  # wrapper: registra a generation automaticamente

load_dotenv()

ASSISTANT_MODEL = os.getenv("ASSISTANT_MODEL", "deepseek-flash")
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "deepseek-v4-pro")

_client = None


def chat(model: str, system: str, user: str, temperature: float, name: str = "llm-call"):
    """Retorna a resposta completa (choices + usage)."""
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
        )
    return _client.chat.completions.create(
        name=name,
        model=model,
        temperature=temperature,
        # thinking vem ligado por padrão e, ligado, ignora temperature
        extra_body={"thinking": {"type": "disabled"}},
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )


def load_prompt(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()
