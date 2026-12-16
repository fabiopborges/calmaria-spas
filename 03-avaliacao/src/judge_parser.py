# src/judge_parser.py
import re

SCORE_PATTERN = re.compile(r"SCORE:\s*(\d+)(?![\d.,]\d)", re.IGNORECASE)
REASON_PATTERN = re.compile(r"REASON:\s*(.+)", re.IGNORECASE | re.DOTALL)


def parse_judge_output(raw_output: str) -> dict:
    """Extrai score (1–5) e justificativa de 'SCORE: X | REASON: ...'."""
    result = {"score_value": None, "reason": "", "parse_ok": False, "raw_output": raw_output}
    if not isinstance(raw_output, str):
        return result

    reason = REASON_PATTERN.search(raw_output)
    if reason:
        result["reason"] = reason.group(1).strip()

    score = SCORE_PATTERN.search(raw_output)
    if score and 1 <= int(score.group(1)) <= 5:
        result["score_value"] = int(score.group(1))
        result["parse_ok"] = True
    return result
