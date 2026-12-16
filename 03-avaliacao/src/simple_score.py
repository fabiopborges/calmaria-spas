import re


def simple_score(answer: str, expected_answer: str) -> dict:
    """mentions_expected: alguma das 5 primeiras palavras da resposta esperada aparece na gerada."""
    answer_words = set(re.findall(r"\w+", answer.lower()))
    first_words = re.findall(r"\w+", expected_answer.lower())[:5]
    return {
        "length": len(answer),
        "expected_length": len(expected_answer),
        "is_long": len(answer) > 200,
        "mentions_expected": any(w in answer_words for w in first_words),
    }
