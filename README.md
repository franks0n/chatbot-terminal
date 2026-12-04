<div align="center">

# 🤖 Chatbot de Terminal

**Um chatbot em Python que conversa direto no seu terminal, sem instalar nada.**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencias](https://img.shields.io/badge/DEPENDENCIAS-ZERO-24c6dc?style=for-the-badge)
![Testes](https://img.shields.io/badge/TESTES-9_PASSANDO-3DDC84?style=for-the-badge)

</div>

---

## ✨ O que ele faz

- 💬 Conversa em português: saudações, despedidas e papo básico
- 🕐 Diz a **hora** e a **data** de verdade
- 😂 Conta **piadas** de programador
- 🧠 **Lembra seu nome** durante a conversa (diga `meu nome é ...`)
- 🔤 Entende **erros de digitação** e frases parecidas
- 🎨 Terminal colorido, com acentos funcionando no Windows, Linux e macOS

## 🚀 Como rodar

Você só precisa do [Python 3.8+](https://www.python.org/downloads/) instalado.

```bash
git clone https://github.com/franks0n/chatbot-terminal.git
cd chatbot-terminal
python chatbot.py
```

> No Linux ou macOS, se `python` não funcionar, use `python3 chatbot.py`.

## 💡 Exemplo de conversa

```text
Você > oi
Bot  > Olá, amigo(a)! Como posso ajudar?

Você > meu nome é Frankson
Bot  > Prazer, Frankson! Vou lembrar do seu nome.

Você > que horas são
Bot  > Agora são 14:32.

Você > conta uma piada
Bot  > Qual o café favorito do programador? Java.

Você > tchau
Bot  > Até logo, Frankson! Foi bom conversar.
```

## 🧠 Como funciona

1. O texto é **normalizado**: minúsculas, sem acento e sem pontuação.
2. Cada intenção em `intents.json` tem várias frases-modelo.
3. O bot dá uma **nota de semelhança** entre o que você digitou e cada frase-modelo, usando comparação de palavras e `difflib`.
4. A intenção com a maior nota responde. Se ninguém passar do limiar, ele usa uma resposta de fallback.

```text
sua frase → normalizar → comparar com os padrões → escolher a melhor → responder
```

## 🗂️ Estrutura

```text
chatbot-terminal/
├── chatbot.py        # lógica do bot e o loop de conversa
├── intents.json      # intenções, frases-modelo e respostas
├── test_chatbot.py   # testes automáticos
└── README.md
```

## ➕ Ensinando algo novo ao bot

Abra o `intents.json` e adicione uma intenção. Não precisa mexer no código:

```json
{
  "nome": "cafe",
  "padroes": ["quer cafe", "vamos tomar um cafe", "cafe"],
  "respostas": ["Café é combustível de programador! ☕"]
}
```

## ✅ Testes

```bash
python -m unittest -v
```

## 🔮 Próximos passos

- [ ] Guardar o nome do usuário em arquivo, para lembrar entre conversas
- [ ] Ligar o bot a uma **API de IA** para respostas mais livres
- [ ] Levar o bot para o **Telegram** ou para uma interface web
- [ ] Adicionar entrada por **voz**

---

<div align="center">

Feito com 💙 por **[Frankson Carvalho](https://github.com/franks0n)** em Manaus, AM

⭐ Se curtiu, deixa uma estrela!

</div>
