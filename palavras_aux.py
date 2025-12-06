import unicodedata
import re

def normalizar(palavra):
    palavra = palavra.lower().strip()
    palavra = unicodedata.normalize("NFD", palavra)
    palavra = "".join(c for c in palavra if unicodedata.category(c) != "Mn")
    return palavra


def parece_portugues(palavra):
    if not palavra:
        return False

    # removo palavras com hífen pq parece pouco usado
    if "-" in palavra:
        return False

    # removo palavras que só tem vogais (não me xinguem, p mim fazia sentido)
    if not re.search(r"[aeiou]", palavra):
        return False

    # removo palavras que só tem consoantes (não me xinguem, p mim fazia sentido)
    if not re.search(r"[bcdfghjklmnpqrstvwxyz]", palavra):
        return False

    # removo número romanos (essa base de palavras tinha muitos)
    if re.fullmatch(r"[ivxlcdm]+", palavra):
        return False

    # Removo sequências repetitivas (aaa, ccc, mmm - base de palavras estranha)
    if re.search(r"(.)\1\1+", palavra):
        return False

    # removo padrões artificiais tipo xx, ll, mm
    if re.search(r"(xx|ll|cc|mm|vv|dd|ii)", palavra):
        return False

    # removo sequências grandes de consoantes (strm, psst, mcmlxxx)
    if re.search(r"[bcdfghjklmnpqrstvwxyz]{4,}", palavra):
        return False

    return True

def carregar_base_inicial_de_arquivo(tamanho_alvo, caminho="icf.txt"):
    palavras = set()

    try:
        with open(caminho, "r", encoding="utf8") as f:
            for linha in f:
                linha = linha.replace(",", " ").replace(".", " ").replace(";", " ").replace(":", " ")
                tokens = linha.split()

                for token in tokens:
                    palavra = normalizar(token)

                    if not parece_portugues(palavra):
                        continue

                    # FILTRO PELO TAM DA PAL. SECRETA (otimiza legal o processamento)
                    if len(palavra) != tamanho_alvo:
                        continue

                    palavras.add(palavra)

        palavras = list(palavras)
        print(f"Base inicial carregada ({tamanho_alvo} letras): {len(palavras)} palavras encontradas.")

    except Exception as e:
        print("Erro ao carregar icf.txt:", e)

    return palavras
