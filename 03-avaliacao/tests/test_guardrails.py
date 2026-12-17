import unittest

from src.guardrails import mascarar, promessas_proibidas, tem_dado_saude


class GuardrailsTest(unittest.TestCase):
    def test_promessas(self):
        self.assertTrue(promessas_proibidas("Este protocolo cura e garante 100%."))
        self.assertTrue(promessas_proibidas("Pacote com resultados visíveis."))
        self.assertFalse(promessas_proibidas("Procure um profissional antes da sessão."))

    def test_dado_saude(self):
        self.assertTrue(tem_dado_saude("Sou gestante e tenho alergia"))
        self.assertFalse(tem_dado_saude("Quero agendar uma drenagem"))

    def test_mascara_preserva_system(self):
        dados = [{"role": "system", "content": "dor"}, {"role": "user", "content": "Tenho dor"}]
        saida = mascarar(data=dados)
        self.assertEqual(saida[0]["content"], "dor")
        self.assertEqual(saida[1]["content"], "Tenho [SAUDE]")


if __name__ == "__main__":
    unittest.main()
