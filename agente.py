import random
from persistencia import carregar_conhecimento, salvar_conhecimento
from palavras_aux import carregar_base_inicial_de_arquivo

class AgenteForca:
    def __init__(self, tamanho_alvo):
        # carrega palavras de acordo com tamanho da palavra secreta p otimizar processamento
        self.tamanho_alvo = tamanho_alvo
        self.conhecimento = carregar_conhecimento()

        if self.conhecimento.get("base_inicial_carregada") is False:
            base = carregar_base_inicial_de_arquivo(self.tamanho_alvo)

            for palavra in base:
                if palavra not in self.conhecimento["palavras_conhecidas"]:
                    self.conhecimento["palavras_conhecidas"].append(palavra)

                    # Atualiza frequência das letras
                    for letra in palavra:
                        self.conhecimento["frequencia_letras"][letra] = \
                            self.conhecimento["frequencia_letras"].get(letra, 0) + 1

            self.conhecimento["base_inicial_carregada"] = True
            salvar_conhecimento(self.conhecimento)

    def escolher_letra(self, estado_atual, usadas):
        # frequência real da língua portuguesa (minha fonte não é confiável acho)
        frequencia_portugues = [
            "a","e","o","s","r","i","n","d","m","u","t","c","l",
            "p","v","g","h","q","b","f","j","z","x","k","w","y"
        ]

        vogais = ["a", "e", "o", "i", "u"]

        # prioridade para chutar vogais (tal qual nos humanos fazemos, acho)
        vogais_disponiveis = [v for v in vogais if v not in usadas]

        if vogais_disponiveis:
            if random.random() < 0.6:
                return vogais_disponiveis[0]

            return random.choice(vogais_disponiveis)

        # chuta consoantes de acordo com a frequencia de uso no portugues 
        consoantes_disponiveis = [l for l in frequencia_portugues if l not in usadas]

        if consoantes_disponiveis:
            if random.random() < 0.7:
                return consoantes_disponiveis[0]

            limite = min(5, len(consoantes_disponiveis))
            return random.choice(consoantes_disponiveis[:limite])

        # se só sobrou as com frequencia baixa ele chuta mesmo assim, fazer o que (mas quase nnc cai nesse trecho)
        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        restantes = [l for l in alfabeto if l not in usadas]
        if restantes:
            return random.choice(restantes)

        return None


    def tentar_chutar_palavra(self, estado_atual, tentadas, palavras_usadas):
        padrao = "".join(estado_atual)
        faltando = estado_atual.count("_")
        tamanho = len(estado_atual)
        
        # Ele só chuta se estiver faltando duas letras, caso contrário retorna none e na main chuta letra
        if faltando > 2:
            return None

        compativeis = []

        for palavra in self.conhecimento["palavras_conhecidas"]:
            if len(palavra) != tamanho:
                continue
            if palavra in palavras_usadas:
                continue

            encaixa = True
            for i in range(tamanho):
                if estado_atual[i] != "_" and estado_atual[i] != palavra[i]:
                    encaixa = False
                    break

            if encaixa:
                compativeis.append(palavra)

        if not compativeis:
            return None

        freq = self.conhecimento["frequencia_letras"]
        compativeis.sort(key=lambda p: sum(freq.get(x,0) for x in p), reverse=True)
        top = compativeis[:3] if len(compativeis) >= 3 else compativeis
        return random.choice(top)
