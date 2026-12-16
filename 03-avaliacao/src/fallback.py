# src/fallback.py
from src.judge import judge_response
from src.langfuse_client import langfuse
from src.llm import chat, load_prompt


def apply_fallback(pergunta_redacted, resposta_esperada, score_original,
                   model_assistant, model_judge, idx) -> dict:
    """
    Regenera com o prompt improved e rejulga.
    O modelo recebe a PERGUNTA original, nunca o judge_input.
    """
    system_prompt = load_prompt("prompts/assistente_improved.md")
    with langfuse.start_as_current_observation(
        name=f"fallback-regeneration-{idx}",
        as_type="span",
        input={"pergunta": pergunta_redacted, "prompt": "assistente_improved.md"},
    ) as span:
        response = chat(model_assistant, system_prompt, pergunta_redacted, temperature=0.2, name="fallback")
        nova_resposta = response.choices[0].message.content
        span.update(output={"nova_resposta": nova_resposta})

    novo = judge_response(pergunta_redacted, resposta_esperada, nova_resposta,
                          model_judge, idx=f"{idx}-fallback")

    if not novo["parse_ok"]:
        sucesso, delta = "sem_nota", None
    else:
        delta = novo["score_value"] - score_original
        sucesso = "melhorou" if delta > 0 else "sem_mudanca" if delta == 0 else "regressao"

    langfuse.create_event(
        name="fallback-applied",
        level="WARNING",
        output={
            "idx": idx,
            "score_original": score_original,
            "novo_score": novo["score_value"],
            "delta": delta,
            "sucesso": sucesso,
            "prompt_usado": "assistente_improved.md",
        },
    )
    return {
        "nova_resposta": nova_resposta,
        "novo_judge_score": novo["judge_score"],
        "novo_score_value": novo["score_value"],
        "novo_parse_ok": novo["parse_ok"],
        "sucesso": sucesso,
        "delta_score": delta,
    }
