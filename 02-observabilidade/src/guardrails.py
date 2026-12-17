# src/guardrails.py — controles dos riscos R-LEG-01 (promessa médica) e R-DAD-01 (dado de saúde)
import re

PROMESSAS = r"\b(cura|curar|curam|garante|garantimos|garantid[oa]s?|definitiv[oa]s?|resultados? vis[ií]ve(?:l|is))\b|100\s?%"
SAUDE = (r"\b(alergi\w*|al[ée]rgic\w*|gr[áa]vid\w*|gravidez|gestantes?|doen[çc]as?|doentes?|dor|dores|acne|"
         r"hipertens\w*|press[ãa]o alta|diabet\w*|h[ée]rnia|les[ãa]o|les[õo]es|cirurgia|hematomas?|c[âa]ncer|"
         r"ansiedade|depress\w*)\b")


def promessas_proibidas(texto: str) -> list[str]:
    """Termos de promessa na resposta. Negações ("não cura") também marcam: decide uma pessoa."""
    return [m.group(0) for m in re.finditer(PROMESSAS, texto, re.IGNORECASE)]


def tem_dado_saude(texto: str) -> bool:
    return bool(re.search(SAUDE, texto, re.IGNORECASE))


def mascarar(data, **_):
    """Máscara do Langfuse: troca termos de saúde nos traces. O modelo recebe o texto normalmente."""
    if isinstance(data, str):
        return re.sub(SAUDE, "[SAUDE]", data, flags=re.IGNORECASE)
    if isinstance(data, dict):
        if data.get("role") == "system":  # prompt e catálogo não são dado de cliente
            return data
        return {k: mascarar(v) for k, v in data.items()}
    if isinstance(data, (list, tuple)):
        return [mascarar(v) for v in data]
    return data
