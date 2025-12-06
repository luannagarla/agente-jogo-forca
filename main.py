import os
import time

from ambiente import Forca
from agente import AgenteForca
from persistencia import salvar_conhecimento
from palavras_aux import carregar_base_inicial_de_arquivo
from frequentes import adicionar_frequente

HANGMAN = [
"""
  +---+
      |
      |
      |
      |
      |
===========
""",
"""
  +---+
  |   |
      |
      |
      |
      |
===========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
===========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
===========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
===========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
===========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
===========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
===========
"""
]

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def mostrar_estado(jogo):
    limpar_tela()
    print(HANGMAN[jogo.erros])
    print("Palavra:", " ".join(jogo.estado))
    print("Tentativas restantes:", jogo.max_erros - jogo.erros)
    print("Letras tentadas:", ", ".join(sorted(jogo.tentadas)))

    print("Histórico:")
    for i, (tipo, valor, resultado) in enumerate(jogo.historico, start=1):
        acerto = "✔️" if resultado else "❌"
        if tipo == "letra":
            print(f"{i}. Tentou letra: {valor} → {acerto}")
        else:
            print(f"{i}. Tentou palavra: {valor} → {acerto}")
    print("\n")

def main():
    limpar_tela()
    print("=== AGENTE INTELIGENTE DA FORCA ===")

    palavra_secreta = input("\nDigite a palavra secreta: ").strip().lower()
    tamanho_alvo = len(palavra_secreta)
    jogo = Forca(palavra_secreta)
    agente = AgenteForca(tamanho_alvo)
    palavras_usadas = set()

    mais_palavras = carregar_base_inicial_de_arquivo(tamanho_alvo)
    for p in mais_palavras:
        if p not in agente.conhecimento["palavras_conhecidas"]:
            agente.conhecimento["palavras_conhecidas"].append(p)
            for letra in p:
                agente.conhecimento["frequencia_letras"][letra] = \
                    agente.conhecimento["frequencia_letras"].get(letra, 0) + 1

    salvar_conhecimento(agente.conhecimento)

    while not jogo.acabou():
        mostrar_estado(jogo)

        chute = agente.tentar_chutar_palavra(
            estado_atual=jogo.estado,
            tentadas=jogo.tentadas,
            palavras_usadas=palavras_usadas
        )

        if chute is not None:
            print(f"Agente tenta chutar a palavra inteira: {chute}")
            resultado = jogo.tentar_palavra(chute)
            if not resultado:
                palavras_usadas.add(chute)

            continue 

        letra = agente.escolher_letra(jogo.estado, jogo.tentadas)
        if letra is None:
            break

        print(f"Agente tenta a letra: {letra}")
        time.sleep(1)
        jogo.tentar_letra(letra)


    mostrar_estado(jogo)
    adicionar_frequente(palavra_secreta)
    
    if jogo.acertou():
        print("\n🎉 O AGENTE GANHOU!")
    else:
        print("\n💀 O AGENTE PERDEU!")
        print("A palavra era:", palavra_secreta)

if __name__ == "__main__":
    main()
