
# Agente jogador de FORCA 🔠

Este projeto implementa um **agente inteligente** capaz de jogar automaticamente o jogo da **forca**, aprendendo novas palavras e tomando decisões de forma autônoma.

Você pode jogar de dois jeitos:

- 🖥️ **Modo Terminal** (estilo clássico)
- 📱 **Modo Visual (Kivy)** com imagens e interface amigável

## 🔨 Pré-requisitos 
Para rodar o projeto, você precisa ter instalado:

- [🐍 Python 3.11](https://www.python.org/downloads/release/python-3116/)

- 📁 Instale o ambiente virtual para o Kivy
  - No terminal, dentro da pasta do projeto:

```bash
python -m venv kivy_env
kivy_env\Scripts\activate
pip install kivy
```

## 🚀  Como rodar 

### Modo terminal 
Baixe o projeto e abra o terminal/prompt na pasta baixada

Exemplo no Windows:

1️⃣ No CMD, digite:
```bash 
cd C:\Users\SeuNome\Donwloads\agent
```

2️⃣ Rode o jogo:
```bash
python jogo_forca.py
```

### Modo visual 
Baixe o projeto e abra o terminal/prompt na pasta baixada

Exemplo no Windows:

1️⃣ No CMD, digite:
```bash 
cd C:\Users\SeuNome\Donwloads\agent
```

2️⃣ Rode o jogo:
```bash
kivy_env\Scripts\activate
python main.py
```

## 🕹️ Funcionamento
Ao iniciar uma partida, o agente carrega automaticamente uma base de palavras do dicionário (palavra.txt) filtrada para ter exatamente o mesmo tamanho da palavra secreta.

Essas palavras são limpas, normalizadas e armazenadas em palavras.json, que funciona como a memória permanente do agente.

**O arquivo palavras_aux.py é responsável por:**

✔ processar o dicionário bruto (palavras.txt)

✔ limpar palavras inválidas

✔ filtrar apenas palavras úteis para o jogo

✔ normalizar acentos (ex.: “coração” → “coracao”)

✔ remover palavras que não parecem português

✔ retornar apenas palavras do tamanho correto


**O arquivo frequentes.py é responsável por:**

✔ melhorar o desempenho da IA

✔ palavras frequentes têm maior probabilidade de serem corretas

✔ reduz a busca dentro do dicionário completo

✔ ajuda o agente a acertar mais rápido

✔ deixa o comportamento mais natural (como um humano chutando palavras comuns)