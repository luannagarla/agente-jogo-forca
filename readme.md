
# Agente jogador de FORCA 🔠

Este projeto implementa um agente inteligente capaz de jogar o jogo da forca automaticamente.

## 🔨 Pré-requisitos 
Para rodar o projeto, você precisa ter instalado:

[🐍 Python 3.10+](https://www.python.org/downloads/)

## 🚀  Como rodar 
Baixe o projeto e abra o terminal/prompt na pasta baixada

Exemplo no Windows:

1️⃣ No CMD, digite:
```bash 
cd C:\Users\SeuNome\Donwloads\agent
```

2️⃣ Rode o jogo:
```bash
python main.py
```

3️⃣ Digite a palavra secreta quando o sistema pedir

## 👩‍💻 Fonte
A base de dados de palavras foi extraída do repositório https://github.com/pythonprobr/palavras

## 🕹️ Funcionamento
Ao iniciar uma partida, o agente carrega automaticamente uma base de palavras do dicionário (palavra.txt) filtrada para ter exatamente o mesmo tamanho da palavra secreta.

Essas palavras são limpas, normalizadas e armazenadas em palavras.json, que funciona como a memória permanente do agente.

O arquivo palavras_aux.py é responsável por:

✔ processar o dicionário bruto (palavras.txt)

✔ limpar palavras inválidas

✔ filtrar apenas palavras úteis para o jogo

✔ normalizar acentos (ex.: “coração” → “coracao”)

✔ remover palavras que não parecem português

✔ retornar apenas palavras do tamanho correto