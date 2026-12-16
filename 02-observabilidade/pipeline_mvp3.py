# pipeline_assistente.py (MVP 3 — versão mínima)
import pandas as pd

from src.langfuse_client import langfuse
from src.llm import ASSISTANT_MODEL, chat, load_prompt

DATASET_PATH = "data/calmaria_interacoes.csv"


def main():
    row = pd.read_csv(DATASET_PATH).iloc[0]
    pergunta = row["pergunta_cliente"]
    system_prompt = load_prompt("prompts/assistente_calmaria.md")

    with langfuse.start_as_current_observation(
        name="assistente-recomendacao-pipeline",
        as_type="span",
        input={"pergunta": pergunta, "categoria": row["categoria"], "intencao": row["intencao"]},
    ) as root_span:
        response = chat(ASSISTANT_MODEL, system_prompt, pergunta, temperature=0.2, name="generation")
        resposta = response.choices[0].message.content
        root_span.update(output={"resposta": resposta})

    langfuse.flush()  # obrigatório em script de curta duração
    print("Resposta:", resposta)


if __name__ == "__main__":
    main()
