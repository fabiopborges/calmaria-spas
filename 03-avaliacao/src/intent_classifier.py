# src/intent_classifier.py
from src.langfuse_client import langfuse
from src.llm import chat, load_prompt

VALID_CLASSES = {
    "recomendar_tratamento",
    "consultar_preco",
    "agendar_horario",
    "tirar_duvida",
    "cancelar_agendamento",
    "reclamar",
    "others",
}


def classify_intent(pergunta: str, model: str) -> dict:
    """Classifica a intenção e registra o span predict-intent."""
    system_prompt = load_prompt("prompts/classificar_intencao.md")
    with langfuse.start_as_current_observation(
        name="predict-intent", as_type="span", input={"pergunta": pergunta}
    ) as span:
        response = chat(model, system_prompt, pergunta, temperature=0, name="classify-intent")
        raw = (response.choices[0].message.content or "").strip()
        predicted = raw.lower().strip(" `.\"'")
        if predicted not in VALID_CLASSES:
            langfuse.create_event(name="invalid-intent-output", output={"raw": raw})
            predicted = "others"
        span.update(output={"predicted_intent": predicted, "raw_output": raw})
    return {"predicted_intent": predicted, "raw_output": raw}
