import unittest

from src.simple_score import simple_score


class SimpleScoreTest(unittest.TestCase):
    def test_retorna_exatamente_quatro_chaves(self):
        self.assertEqual(set(simple_score("a", "b")), {"length", "expected_length", "is_long", "mentions_expected"})

    def test_is_long_e_estritamente_maior_que_200(self):
        self.assertFalse(simple_score("x" * 200, "y")["is_long"])
        self.assertTrue(simple_score("x" * 201, "y")["is_long"])

    def test_menciona_termo_esperado(self):
        self.assertTrue(simple_score("Indico a massagem.", "Recomendo a Massagem Profunda")["mentions_expected"])

    def test_considera_so_as_cinco_primeiras_palavras(self):
        r = simple_score("Temos pedras quentes.", "Sim o spa day casal inclui pedras")
        self.assertFalse(r["mentions_expected"])


if __name__ == "__main__":
    unittest.main()
