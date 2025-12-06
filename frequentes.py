import os

def carregar_frequentes(tamanho, caminho="frequentes.txt"):
    if not os.path.exists(caminho):
        return []

    with open(caminho, "r", encoding="utf8") as f:
        palavras = [
            linha.strip().lower()
            for linha in f
            if linha.strip().isalpha()
        ]

    return [p for p in palavras if len(p) == tamanho]

def adicionar_frequente(palavra, caminho="frequentes.txt"):
    palavra = palavra.strip().lower()

    if not os.path.exists(caminho):
        with open(caminho, "w", encoding="utf8") as f:
            pass  # arquivo vazio

    with open(caminho, "r", encoding="utf8") as f:
        existentes = {linha.strip().lower() for linha in f if linha.strip()}

    # add se não existir
    if palavra not in existentes:
        existentes.add(palavra)

        # regravar ordenado
        with open(caminho, "w", encoding="utf8") as f:
            for p in sorted(existentes):
                f.write(p + "\n")

        print(f"\n📈 Palavra adicionada ao frequentes.txt: {palavra}")
    else:
        print(f"\nℹ️ Palavra já estava em frequentes.txt: {palavra}")
