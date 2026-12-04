"""Chatbot de terminal em Python, baseado em regras (sem bibliotecas externas).

Como funciona:
1. O texto digitado é normalizado (minúsculas, sem acento, sem pontuação).
2. Cada intenção do arquivo intents.json tem vários padrões de frase.
3. O bot dá uma nota de semelhança entre o texto e cada padrão e responde
   com a intenção de maior nota. Se ninguém passar do limiar, usa o fallback.
"""

import difflib
import json
import os
import random
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

ARQUIVO_INTENCOES = Path(__file__).with_name("intents.json")
LIMIAR = 0.6

CIANO = "\033[96m"
ROXO = "\033[95m"
CINZA = "\033[90m"
RESET = "\033[0m"


def normalizar(texto):
    """Minúsculas, sem acentos e sem pontuação."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def pontuar(entrada, padrao):
    """Nota de 0 a 1 de quanto o texto digitado se parece com o padrão."""
    if entrada == padrao:
        return 1.0
    palavras_entrada = set(entrada.split())
    palavras_padrao = padrao.split()
    if palavras_padrao and all(p in palavras_entrada for p in palavras_padrao):
        return 0.8 + 0.2 * len(palavras_padrao) / max(len(palavras_entrada), 1)
    return difflib.SequenceMatcher(None, entrada, padrao).ratio() * 0.9


class Chatbot:
    def __init__(self, dados):
        self.fallback = dados["fallback"]
        self.intencoes = dados["intencoes"]
        self.nome_usuario = None
        for intencao in self.intencoes:
            intencao["_padroes"] = [normalizar(p) for p in intencao["padroes"]]

    @classmethod
    def de_arquivo(cls, caminho=ARQUIVO_INTENCOES):
        with open(caminho, encoding="utf-8") as f:
            return cls(json.load(f))

    def _contexto(self):
        agora = datetime.now()
        return {
            "nome": self.nome_usuario or "amigo(a)",
            "hora": agora.strftime("%H:%M"),
            "data": agora.strftime("%d/%m/%Y"),
        }

    def _detectar_nome(self, texto):
        achou = re.search(
            r"(?:meu nome (?:é|e)|me chamo|pode me chamar de)\s+([A-Za-zÀ-ÿ]+)",
            texto,
            re.IGNORECASE,
        )
        return achou.group(1).capitalize() if achou else None

    def melhor_intencao(self, entrada):
        entrada_norm = normalizar(entrada)
        melhor, melhor_nota = None, 0.0
        for intencao in self.intencoes:
            for padrao in intencao["_padroes"]:
                nota = pontuar(entrada_norm, padrao)
                if nota > melhor_nota:
                    melhor, melhor_nota = intencao, nota
        if melhor_nota >= LIMIAR:
            return melhor, melhor_nota
        return None, melhor_nota

    def responder(self, entrada):
        """Devolve (resposta, deve_sair)."""
        entrada = entrada.strip()
        if not entrada:
            return "Digite alguma coisa para a gente conversar.", False

        nome = self._detectar_nome(entrada)
        if nome:
            self.nome_usuario = nome
            return f"Prazer, {nome}! Vou lembrar do seu nome.", False

        intencao, _ = self.melhor_intencao(entrada)
        if intencao is None:
            return random.choice(self.fallback), False

        if intencao.get("acao") == "meu_nome":
            if self.nome_usuario:
                return f"Seu nome é {self.nome_usuario}.", False
            return "Ainda não sei! Diga: meu nome é ... e eu guardo.", False

        resposta = random.choice(intencao["respostas"]).format_map(self._contexto())
        return resposta, intencao.get("acao") == "sair"


def preparar_terminal():
    """Garante acentos e cores no Windows, Linux e macOS."""
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    os.system("")  # ativa cores ANSI no terminal do Windows


def colorir(texto, cor):
    if os.environ.get("NO_COLOR") or not sys.stdout.isatty():
        return texto
    return f"{cor}{texto}{RESET}"


def main():
    preparar_terminal()
    bot = Chatbot.de_arquivo()
    print(colorir("=" * 50, CINZA))
    print(colorir("  Chatbot de terminal  |  feito por Frankson Carvalho", ROXO))
    print(colorir("  Digite 'ajuda' para começar ou 'tchau' para sair", CINZA))
    print(colorir("=" * 50, CINZA))

    while True:
        try:
            entrada = input(colorir("\nVocê > ", CIANO))
        except (EOFError, KeyboardInterrupt):
            print(colorir("\nBot  > Até logo!", ROXO))
            break
        resposta, sair = bot.responder(entrada)
        print(colorir("Bot  > ", ROXO) + resposta)
        if sair:
            break


if __name__ == "__main__":
    main()
