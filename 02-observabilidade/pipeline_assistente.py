# pipeline_assistente.py (MVP 4 — refatorado)
from datetime import datetime

import pandas as pd
from langfuse import propagate_attributes

from src.langfuse_client import langfuse
from src.llm import ASSISTANT_MODEL, chat, load_prompt
from src.pii_redaction import redact_pii

DATASET_PATH = "data/calmaria_interacoes.csv"
PROMPT_FILES = {
    "baseline": "prompts/assistente_baseline.md",
    "improved": "prompts/assistente_improved.md",
}


def load_dataset(path: str, row_index: int = 0) -> dict:
    row = pd.read_csv(path).iloc[row_index]
    return {
        "pergunta": row["pergunta_cliente"],
        "categoria": row["categoria"],
        "intencao": row["intencao"],
        "perfil": row["perfil_cliente"],
    }


def run_prompt_version(version: str, prompt_file: str, pergunta: str) -> str:
    with langfuse.start_as_current_observation(
        name=f"run-{version}", as_type="span",
        input={"pergunta": pergunta, "prompt_version": version},
    ) as run_span:
        with langfuse.start_as_current_observation(
            name="load-prompt", as_type="span", input={"prompt_file": prompt_file}
        ) as lp_span:
            system_prompt = load_prompt(prompt_file)
            lp_span.update(output={"prompt_content": system_prompt, "versao": version})

        response = chat(ASSISTANT_MODEL, system_prompt, pergunta, temperature=0.2, name="generation")
        resposta = response.choices[0].message.content
        usage = response.usage
        run_span.update(output={"resposta": resposta})
        langfuse.create_event(name="usage", output={
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens,
        })
    return resposta


def main():
    session_id = f"mvp4-comparacao-prompts-{datetime.now():%Y%m%d-%H%M%S}"

    # propagate_attributes envolve o span raiz: todos os spans herdam os atributos
    with propagate_attributes(
        trace_name="assistente-recomendacao-pipeline",
        session_id=session_id,
        user_id="sistema-experimento",
        tags=["assistente-spa", "recomendacao", ASSISTANT_MODEL],
        metadata={"environment": "development", "version": "v1", "dataset_path": DATASET_PATH},
    ):
        with langfuse.start_as_current_observation(
            name="assistente-recomendacao-pipeline", as_type="span"
        ) as root_span:
            with langfuse.start_as_current_observation(
                name="load-dataset", as_type="span",
                input={"dataset_path": DATASET_PATH, "row_index": 0},
            ) as ds_span:
                dados = load_dataset(DATASET_PATH, row_index=0)
                ds_span.update(output=dados)

            with langfuse.start_as_current_observation(
                name="preprocessing", as_type="span"
            ) as prep_span:
                original = dados["pergunta"]
                pergunta, entidades = redact_pii(original.strip())
                # o input registrado já vai redigido: o texto cru nunca chega ao trace
                prep_span.update(
                    input={"pergunta": pergunta},
                    output={"pergunta_limpa": pergunta, "pii_redacted": bool(entidades), "entidades": entidades},
                    metadata={"comprimento_original": len(original), "comprimento_limpo": len(pergunta)},
                )

            # load-dataset registra a linha crua: o dataset é sintético e sem PII
            respostas = {
                f"resposta_{v}": run_prompt_version(v, f, pergunta) for v, f in PROMPT_FILES.items()
            }
            root_span.update(input={"pergunta": pergunta}, output=respostas)

    langfuse.flush()
    print("Trace enviado. session_id:", session_id)


if __name__ == "__main__":
    main()
