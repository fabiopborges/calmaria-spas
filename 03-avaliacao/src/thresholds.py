# src/thresholds.py
SCORE_THRESHOLD_REVIEW = 3    # score <= 3 → review
SCORE_THRESHOLD_FALLBACK = 2  # score <= 2 → critical (fallback automático)


def classify_severity(score: int, parse_ok: bool = True) -> str:
    if not parse_ok:
        return "sem_nota"  # falha técnica: revisão humana, sem fallback
    if score <= SCORE_THRESHOLD_FALLBACK:
        return "critical"
    if score <= SCORE_THRESHOLD_REVIEW:
        return "review"
    return "ok"
