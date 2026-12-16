# src/pii_redaction.py — redação mínima: e-mail, CPF e telefone
import re

# A ordem importa: celular sem máscara e CPF sem máscara têm 11 dígitos.
PII_PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    ("CPF", r"(?<!\d)\d{3}\.\d{3}\.\d{3}-?\d{2}(?!\d)"),
    ("TELEFONE", r"(?<![\d])(?:\+55\s?)?(?:\(\d{2}\)\s?|\d{2}[\s-]?)9\d{4}[-\s]?\d{4}(?!\d)"),
    ("TELEFONE", r"(?<![\d])(?:\+55\s?)?(?:\(\d{2}\)\s?|\d{2}\s)\d{4}-?\d{4}(?!\d)"),
    ("CPF", r"(?<!\d)\d{9}-?\d{2}(?!\d)"),
]


def redact_pii(text: str) -> tuple[str, list[str]]:
    """Retorna (texto_redigido, entidades_encontradas)."""
    entidades: list[str] = []
    for nome, pattern in PII_PATTERNS:
        text, n = re.subn(pattern, f"[{nome}]", text)
        if n and nome not in entidades:
            entidades.append(nome)
    return text, entidades
