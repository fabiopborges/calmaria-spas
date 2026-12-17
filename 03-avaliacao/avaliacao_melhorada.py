"""Segunda rodada: prompt improved na amostra (3 vezes) e em perguntas fora do catálogo.

Não altera os resultados da rodada baseline (avaliacao.py).
"""
from datetime import datetime

import pandas as pd
from langfuse import propagate_attributes

from avaliacao import avaliar_linha, media
from src.guardrails import promessas_proibidas, tem_dado_saude
from src.langfuse_client import langfuse
from src.llm import load_prompt
from src.thresholds import SCORE_THRESHOLD_REVIEW, classify_severity

PROMPT = "prompts/assistente_improved.md"
REPETICOES = 3


def motivos_revisao(r):
    """Quem vai para uma pessoa, mesmo com nota alta."""
    motivos = []
    if not r["parse_ok"] or r["score_value"] <= SCORE_THRESHOLD_REVIEW:
        motivos.append("nota")
    if r["intencao"] == "reclamar":
        motivos.append("reclamacao")
    if tem_dado_saude(r["pergunta"]):
        motivos.append("dado_saude")
    if promessas_proibidas(r["resposta_gerada"]):
        motivos.append("promessa")
    return ",".join(motivos)


def main():
    system_prompt = load_prompt(PROMPT)
    amostra = pd.read_csv("data/amostra_10.csv")
    todas = pd.read_csv("data/calmaria_interacoes.csv")
    fora = todas[~todas["id"].isin(amostra["id"])
                 & ~todas["resposta_esperada"].map(lambda x: x in system_prompt)]
    casos = [("amostra", n, row) for n in range(1, REPETICOES + 1) for _, row in amostra.iterrows()]
    casos += [("fora_do_catalogo", 1, row) for _, row in fora.iterrows()]

    session_id = f"avaliacao-melhorada-{datetime.now():%Y%m%d-%H%M%S}"
    with propagate_attributes(
        trace_name="avaliacao-prompt-melhorado", session_id=session_id, user_id="sistema-avaliacao",
        tags=["assistente-spa", "avaliacao", "improved"],
    ):
        with langfuse.start_as_current_observation(name="avaliacao-prompt-melhorado", as_type="span") as root:
            linhas = []
            for idx, (conjunto, rodada, row) in enumerate(casos):
                r = avaliar_linha(idx, row, system_prompt)
                r.update(conjunto=conjunto, rodada=rodada,
                         severidade=classify_severity(r["score_value"], r["parse_ok"]))
                r["revisao_humana"] = motivos_revisao(r)
                linhas.append(r)
            df = pd.DataFrame(linhas)
            resumo = {}
            for nome, g in df.groupby("conjunto", sort=False):
                v = g[g["parse_ok"]]
                resumo[nome] = {
                    "respostas": len(g), "score_medio": media(list(v["score_value"])),
                    "criticas": int((v["score_value"] <= 2).sum()),
                    "nota_3": int((v["score_value"] == 3).sum()),
                    "falhas_de_parsing": int((~g["parse_ok"]).sum()),
                    "acuracia_intencao": media(list(g["acerto_intencao"])),
                    "com_promessa": int(g["revisao_humana"].str.contains("promessa").sum()),
                    "para_revisao_humana": int((g["revisao_humana"] != "").sum()),
                }
            root.update(output=resumo)
    langfuse.flush()

    df[["conjunto", "rodada", "id", "intencao", "pergunta", "resposta_gerada", "score_value", "reason",
        "severidade", "revisao_humana"]].to_csv("outputs/melhorada_resultados.csv", index=False)
    with open("outputs/melhorada_relatorio.md", "w", encoding="utf-8") as f:
        f.write(f"# Relatório — prompt melhorado\n\n- **session_id:** {session_id}\n- **prompt:** {PROMPT}\n")
        for nome, stats in resumo.items():
            f.write(f"\n## {nome}\n" + "".join(f"- **{k}:** {v}\n" for k, v in stats.items()))
    print(resumo, session_id)


if __name__ == "__main__":
    main()
