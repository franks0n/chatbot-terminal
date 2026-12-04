import unittest

from chatbot import Chatbot, normalizar


class TestChatbot(unittest.TestCase):
    def setUp(self):
        self.bot = Chatbot.de_arquivo()

    def test_normalizar_remove_acentos_e_pontuacao(self):
        self.assertEqual(normalizar("  Olá, Tudo BEM?!  "), "ola tudo bem")

    def test_saudacao(self):
        resposta, sair = self.bot.responder("Oi!")
        self.assertFalse(sair)
        self.assertTrue(any(p in resposta for p in ("Olá", "Oi", "E aí")))

    def test_hora_tem_formato_hh_mm(self):
        resposta, _ = self.bot.responder("que horas são?")
        self.assertRegex(resposta, r"\d{2}:\d{2}")

    def test_guarda_o_nome(self):
        self.bot.responder("meu nome é joão")
        resposta, _ = self.bot.responder("qual é o meu nome?")
        self.assertIn("João", resposta)

    def test_nome_desconhecido(self):
        resposta, _ = self.bot.responder("como eu me chamo?")
        self.assertIn("Ainda não sei", resposta)

    def test_despedida_encerra(self):
        _, sair = self.bot.responder("tchau")
        self.assertTrue(sair)

    def test_erro_de_digitacao_ainda_entende(self):
        resposta, sair = self.bot.responder("obrigadoo")
        self.assertFalse(sair)
        self.assertTrue(any(p in resposta for p in ("Por nada", "Disponha")))

    def test_fallback_para_texto_sem_sentido(self):
        resposta, sair = self.bot.responder("xkqz wvbn plmt")
        self.assertFalse(sair)
        self.assertIn(resposta, self.bot.fallback)

    def test_entrada_vazia(self):
        resposta, sair = self.bot.responder("   ")
        self.assertFalse(sair)
        self.assertTrue(resposta)


if __name__ == "__main__":
    unittest.main()
