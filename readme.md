# 🤖 AI Agent: Autonomous Hangman Player

Este projeto implementa um **agente inteligente** capaz de jogar automaticamente o jogo da **forca**, utilizando estratégias baseadas em **frequência de palavras** e **filtragem dinâmica de hipóteses**.

O sistema simula um processo de tomada de decisão semelhante ao humano, aprendendo e refinando suas escolhas ao longo do jogo.

---

## 🎯 Objetivo

Desenvolver um agente capaz de:

- Jogar forca de forma autônoma
- Tomar decisões com base em informação parcial
- Reduzir o espaço de busca dinamicamente
- Melhorar sua eficiência com heurísticas linguísticas

---

## 🧠 Abordagem de IA

O agente utiliza uma estratégia baseada em:

### 🔹 Filtragem de hipóteses
- Seleciona apenas palavras com o mesmo tamanho da palavra secreta
- Remove palavras incompatíveis a cada nova tentativa

### 🔹 Heurística de frequência
- Prioriza palavras mais frequentes no idioma
- Aumenta a probabilidade de acertos iniciais

### 🔹 Normalização de dados
- Remove acentos
- Filtra palavras inválidas
- Mantém consistência no processamento

---

## 🎮 Modos de Execução

- 🖥️ **Modo Terminal** → execução simples via console  
- 📱 **Modo Visual (Kivy)** → interface gráfica com elementos visuais

---

## 🔨 Pré-requisitos

- 🐍 Python 3.11  
- 📦 Biblioteca Kivy (para modo visual)

### Instalação do ambiente:

```bash
python -m venv kivy_env
kivy_env\Scripts\activate
pip install kivy
