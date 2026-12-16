import unittest

from src.thresholds import classify_severity


class ClassifySeverityTest(unittest.TestCase):
    def test_limites(self):
        esperado = {1: "critical", 2: "critical", 3: "review", 4: "ok", 5: "ok"}
        for nota, severidade in esperado.items():
            with self.subTest(nota=nota):
                self.assertEqual(classify_severity(nota), severidade)

    def test_falha_de_parsing_nao_dispara_fallback(self):
        self.assertEqual(classify_severity(0, parse_ok=False), "sem_nota")


if __name__ == "__main__":
    unittest.main()
