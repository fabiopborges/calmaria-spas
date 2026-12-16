# src/judge.py
from src.judge_parser import parse_judge_output
from src.langfuse_client import langfuse
from src.llm import chat, load_prompt


def build_judge_input(pergunta: str, resposta_esperada: str, resposta_gerada: str) -> str:
    return (
        f"PERGUNTA:\n{pergunta}\n\n"
        f"RESPOSTA_ESPERADA:\n{resposta_esperada}\n\n"
        f"RESPOSTA_GERADA:\n{resposta_gerada}\n"
    )


def judge_response(pergunta, resposta_esperada, resposta_gerada, model, idx) -> dict:
    """
    Julga uma resposta. Em falha, registra score_value=0 com parse_ok=False:
    o 0 marca "sem nota" e NÃO entra em médias nem dispara fallback.
    """
    system_prompt = load_prompt("prompts/juiz_calmaria.md")
    judge_input = build_judge_input(pergunta, resposta_esperada, resposta_gerada)

    with langfuse.start_as_current_observation(
        name=f"judge-answer-{idx}",
        as_type="span",
        input={
            "pergunta": pergunta,
            "resposta_esperada": resposta_esperada,
            "resposta_gerada": resposta_gerada,
        },
    ) as span:
        judge_score, error = "", None
        try:
            response = chat(model, system_prompt, judge_input, temperature=0, name="judge")
            judge_score = (response.choices[0].message.content or "").strip()
        except Exception as e:  # rede, timeout, saldo etc.
            error = str(e)

        parsed = parse_judge_output(judge_score)
        result = {
            "judge_score": judge_score,
            "score_value": parsed["score_value"] if parsed["parse_ok"] else 0,
            "reason": parsed["reason"],
            "parse_ok": parsed["parse_ok"],
            "fallback_applied": not parsed["parse_ok"],
        }
        if parsed["parse_ok"]:
            span.update(output=result)
        else:
            span.update(output=result, level="ERROR", status_message=error or "Parsing failed")
            langfuse.create_event(name="parse-error", level="ERROR", output={"raw": judge_score, "error": error})
    return result
