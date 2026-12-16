import unittest

from src.judge_parser import parse_judge_output


class JudgeParserTest(unittest.TestCase):
    def test_formato_esperado(self):
        r = parse_judge_output("SCORE: 4 | REASON: clara")
        self.assertEqual((r["score_value"], r["reason"], r["parse_ok"]), (4, "clara", True))

    def test_saidas_invalidas_nao_viram_nota(self):
        for saida in ["", "nota boa", "SCORE: 0 | REASON: x", "SCORE: 6", "SCORE: 4,5", "SCORE: 4.5", None]:
            with self.subTest(saida=saida):
                r = parse_judge_output(saida)
                self.assertFalse(r["parse_ok"])
                self.assertIsNone(r["score_value"])


if __name__ == "__main__":
    unittest.main()
