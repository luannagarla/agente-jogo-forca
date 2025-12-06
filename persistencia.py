import json
import os

ARQUIVO = "palavras.json"

def carregar_conhecimento():
    # Se não existir ainda, cria com estrutura inicial
    if not os.path.exists(ARQUIVO):
        conhecimento_inicial = {
            "frequencia_letras": {},
            "palavras_conhecidas": [],
            "base_inicial_carregada": False
        }

        with open(ARQUIVO, "w") as f:
            json.dump(conhecimento_inicial, f, indent=4)

        return conhecimento_inicial

    # Se já existir, lê normalmente
    with open(ARQUIVO, "r") as f:
        return json.load(f)

def salvar_conhecimento(conhecimento):
    with open(ARQUIVO, "w") as f:
        json.dump(conhecimento, f, indent=4)