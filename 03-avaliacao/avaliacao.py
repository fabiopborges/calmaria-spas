"""Avaliação em batch: intenção, simple_score, LLM-as-Judge e priorização com fallback."""
import json
from collections import Counter
from datetime import datetime

import pandas as pd
from langfuse import propagate_attributes

from src.fallback import apply_fallback
from src.intent_classifier import classify_intent
from src.judge import judge_response
from src.langfuse_client import langfuse
from src.llm import ASSISTANT_MODEL, JUDGE_MODEL, chat, load_prompt
from src.pii_redaction import redact_pii
from src.simple_score import simple_score
from src.thresholds import SCORE_THRESHOLD_FALLBACK, SCORE_THRESHOLD_REVIEW, classify_severity

AMOSTRA_PATH = "data/amostra_10.csv"
PROMPT_AVALIADO = "prompts/assistente_baseline.md"
ORDEM = {"critical": 0, "sem_nota": 1, "review": 2}


def media(valores):
    return round(sum(valores) / len(valores), 2) if valores else None


def avaliar_linha(idx, row, system_prompt):
    pergunta, _ = redact_pii(row["pergunta_cliente"].strip())
    esperada = row["resposta_esperada"]

    # avaliação objetiva de intenção
    predicted = classify_intent(pergunta, ASSISTANT_MODEL)["predicted_intent"]
    with langfuse.start_as_current_observation(
        name="evaluation-intent", as_type="span",
        input={"predicted_intent": predicted, "ground_truth": row["intencao"]},
    ) as span:
        acerto = int(predicted == row["intencao"])
        span.update(output={"score_binary": acerto})

    # resposta aberta, simple_score e juiz
    with langfuse.start_as_current_observation(
        name=f"evaluation-{idx}", as_type="span",
        input={"pergunta": pergunta, "resposta_esperada": esperada},
    ) as eval_span:
        with langfuse.start_as_current_observation(
            name=f"generate-answer-{idx}", as_type="span", input={"pergunta": pergunta}
        ) as gen_span:
            response = chat(ASSISTANT_MODEL, system_prompt, pergunta, temperature=0.2, name="generation")
            resposta = response.choices[0].message.content
            simples = simple_score(resposta, esperada)
            gen_span.update(output={"resposta_gerada": resposta}, metadata={"simple_score": simples})

        julgado = judge_response(pergunta, esperada, resposta, JUDGE_MODEL, idx)
        eval_span.update(output={k: julgado[k] for k in ("score_value", "parse_ok")})

    return {
        "id": int(row["id"]), "pergunta": pergunta, "categoria": row["categoria"],
        "intencao": row["intencao"], "predicted_intent": predicted, "acerto_intencao": acerto,
        "resposta_esperada": esperada, "resposta_gerada": resposta, **simples, **julgado,
    }


def analisar_prioridades(linhas):
    """Fora do loop: filtra review (<= 3) e critical (<= 2), aplica fallback e consolida."""
    with langfuse.start_as_current_observation(name="analyze-priority-cases", as_type="span") as span:
        for r in linhas:
            r["severidade"] = classify_severity(r["score_value"], r["parse_ok"])
        validas = [r for r in linhas if r["parse_ok"]]
        review_cases = [r for r in validas if r["score_value"] <= SCORE_THRESHOLD_REVIEW]
        critical = [r for r in validas if r["score_value"] <= SCORE_THRESHOLD_FALLBACK]

        fallbacks = []
        for r in critical:
            novo = apply_fallback(r["pergunta"], r["resposta_esperada"], r["score_value"],
                                  ASSISTANT_MODEL, JUDGE_MODEL, idx=r["id"])
            fallbacks.append({"id": r["id"], "pergunta": r["pergunta"], "categoria": r["categoria"],
                              "intencao": r["intencao"], "score_original": r["score_value"], **novo})

        julgados = [f for f in fallbacks if f["novo_parse_ok"]]
        stats = {
            "total_casos": len(linhas),
            "acuracia_intencao": media([r["acerto_intencao"] for r in linhas]),
            "proporcao_is_long": media([int(r["is_long"]) for r in linhas]),
            "proporcao_mentions_expected": media([int(r["mentions_expected"]) for r in linhas]),
            "score_medio": media([r["score_value"] for r in validas]),
            "distribuicao_score": dict(sorted(Counter(r["score_value"] for r in validas).items())),
            "falhas_de_parsing": len(linhas) - len(validas),
            "severidades": dict(Counter(r["severidade"] for r in linhas)),
            "review_cases": len(review_cases),
            "critical": len(critical),
            "total_fallbacks": len(fallbacks),
            "resultado_fallback": dict(Counter(f["sucesso"] for f in fallbacks)),
            "score_medio_critical_antes": media([f["score_original"] for f in julgados]),
            "score_medio_critical_depois": media([f["novo_score_value"] for f in julgados]),
            "categorias_critical": dict(Counter(r["categoria"] for r in critical).most_common()),
            "intencoes_critical": dict(Counter(r["intencao"] for r in critical).most_common()),
        }
        span.update(input={"review_ids": [r["id"] for r in review_cases]}, output=stats)
    return stats, fallbacks


def salvar(linhas, stats, fallbacks, session_id):
    df = pd.DataFrame(linhas)
    df[["id", "intencao", "predicted_intent", "acerto_intencao"]].to_csv("outputs/intent_results.csv", index=False)
    df[["id", "length", "expected_length", "is_long", "mentions_expected"]].to_csv(
        "outputs/simple_score_results.csv", index=False)
    df[["id", "pergunta", "resposta_esperada", "resposta_gerada", "judge_score", "score_value",
        "reason", "parse_ok", "severidade"]].to_csv("outputs/judge_results.csv", index=False)

    colunas = ["id", "pergunta", "categoria", "intencao", "score_original", "nova_resposta",
               "novo_judge_score", "novo_score_value", "delta_score", "sucesso"]
    pd.DataFrame(fallbacks, columns=colunas).to_csv("outputs/fallback_results.csv", index=False)

    # critical primeiro; na mesma severidade, reclamações antes
    fila = sorted((r for r in linhas if r["severidade"] != "ok"),
                  key=lambda r: (ORDEM[r["severidade"]], r["intencao"] != "reclamar", r["id"]))
    pd.DataFrame(fila, columns=["id", "severidade", "score_value", "categoria", "intencao"]).to_csv(
        "outputs/fila_revisao_humana.csv", index=False)

    with open("outputs/relatorio_avaliacao.md", "w", encoding="utf-8") as f:
        f.write("# Relatório — Avaliação automatizada\n\n")
        f.write(f"- **session_id:** {session_id}\n- **amostra:** {AMOSTRA_PATH}\n")
        f.write(f"- **prompt avaliado:** {PROMPT_AVALIADO}\n")
        f.write(f"- **assistente / juiz:** {ASSISTANT_MODEL} / {JUDGE_MODEL}\n\n## Métricas\n")
        for chave, valor in stats.items():
            f.write(f"- **{chave}:** {valor}\n")


def main():
    df = pd.read_csv(AMOSTRA_PATH)
    system_prompt = load_prompt(PROMPT_AVALIADO)
    session_id = f"avaliacao-batch-{datetime.now():%Y%m%d-%H%M%S}"

    with propagate_attributes(
        trace_name="assistente-recomendacao-pipeline",
        session_id=session_id,
        user_id="sistema-avaliacao",
        tags=["assistente-spa", "avaliacao", "llm-as-judge", "fallback"],
        metadata={"environment": "development", "version": "v1", "amostra": str(len(df)),
                  "prompt_avaliado": PROMPT_AVALIADO, "judge_model": JUDGE_MODEL,
                  "thresholds": f"review={SCORE_THRESHOLD_REVIEW},fallback={SCORE_THRESHOLD_FALLBACK}"},
    ):
        with langfuse.start_as_current_observation(
            name="assistente-recomendacao-pipeline", as_type="span", input={"dataset": AMOSTRA_PATH}
        ) as root:
            linhas = [avaliar_linha(idx, row, system_prompt) for idx, row in df.iterrows()]
            stats, fallbacks = analisar_prioridades(linhas)
            root.update(output=stats)

    langfuse.flush()
    salvar(linhas, stats, fallbacks, session_id)
    print(json.dumps(stats, indent=2, ensure_ascii=False))
    print("session_id:", session_id)


if __name__ == "__main__":
    main()
