# src/langfuse_client.py
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

langfuse = get_client()  # instância única, reusada por todos os módulos


def validate_connection() -> bool:
    """Confere as chaves e envia um trace de teste."""
    if not langfuse.auth_check():
        return False
    with langfuse.start_as_current_observation(name="connection-test", as_type="span") as span:
        span.update(output={"status": "ok"})
    langfuse.flush()
    return True


if __name__ == "__main__":
    print("Conexão validada:", validate_connection())
