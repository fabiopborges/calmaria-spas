import unittest

from src.pii_redaction import redact_pii


class RedactPiiTest(unittest.TestCase):
    def test_redige_formatos_conhecidos(self):
        casos = {
            "Meu CPF é 123.456.789-00": ("Meu CPF é [CPF]", ["CPF"]),
            "CPF 12345678900": ("CPF [CPF]", ["CPF"]),
            "Ligue para (11) 99999-8888": ("Ligue para [TELEFONE]", ["TELEFONE"]),
            "Meu zap é 11999998888": ("Meu zap é [TELEFONE]", ["TELEFONE"]),
            "Fixo (11) 3333-4444": ("Fixo [TELEFONE]", ["TELEFONE"]),
            "Envie para maria@email.com": ("Envie para [EMAIL]", ["EMAIL"]),
        }
        for entrada, esperado in casos.items():
            with self.subTest(entrada=entrada):
                self.assertEqual(redact_pii(entrada), esperado)

    def test_nao_altera_texto_sem_pii(self):
        for texto in ["Massagem Relaxante por R$180", "Pacote de R$1.800 em 2027"]:
            self.assertEqual(redact_pii(texto), (texto, []))

    def test_limitacao_dado_de_saude_nao_e_redigido(self):
        texto = "Tenho alergia e sou gestante"
        self.assertEqual(redact_pii(texto), (texto, []))


if __name__ == "__main__":
    unittest.main()
