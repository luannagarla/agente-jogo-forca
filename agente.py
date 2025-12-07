import random
from persistencia import carregar_conhecimento, salvar_conhecimento
from palavras_aux import carregar_base_inicial_de_arquivo
from frequentes import carregar_frequentes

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
            # escolha com peso (mais aleatório e natural)
            chances = [0.40, 0.30, 0.30]   
            escolha_tipo = random.choices([1, 2, 3], weights=chances, k=1)[0]

            if escolha_tipo == 1:
                return min(vogais_disponiveis, key=lambda v: vogais.index(v))

            elif escolha_tipo == 2:
                return random.choice(vogais_disponiveis)

            else:
                # aleatória, mas favorece "a, e, o"
                principais = [v for v in ["a", "e", "o"] if v in vogais_disponiveis]
                if principais:
                    return random.choice(principais)
                return random.choice(vogais_disponiveis)

        # chuta consoantes de acordo com a frequencia de uso no portugues 
        consoantes_disponiveis = [l for l in frequencia_portugues if l not in usadas]

        if consoantes_disponiveis:
            chances = [0.50, 0.30, 0.20] 
            escolha_tipo = random.choices([1, 2, 3], weights=chances, k=1)[0]

            if escolha_tipo == 1:
                return consoantes_disponiveis[0]

            elif escolha_tipo == 2:
                limite = min(5, len(consoantes_disponiveis))
                top5 = consoantes_disponiveis[:limite]
                return random.choice(top5)

            else:
                return random.choice(consoantes_disponiveis)

        # se só sobrou as com frequencia baixa ele chuta mesmo assim, fazer o que (mas quase nnc cai nesse trecho)
        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        restantes = [l for l in alfabeto if l not in usadas]
        if restantes:
            return random.choice(restantes)

        return None


    def tentar_chutar_palavra(self, estado_atual, tentadas, palavras_usadas):
        faltando = estado_atual.count("_")
        tamanho = len(estado_atual)

        if faltando > 2:
            return None

        comp_frequentes = []
        comp_normais = []

        # buscar nas frequentes
        for palavra in carregar_frequentes(tamanho):
            if palavra in palavras_usadas:
                continue

            encaixa = True
            for i in range(tamanho):
                if estado_atual[i] != "_" and estado_atual[i] != palavra[i]:
                    encaixa = False
                    break

            if encaixa:
                comp_frequentes.append(palavra)

        # buscar na base geral
        for palavra in self.conhecimento["palavras_conhecidas"]:
            if len(palavra) != tamanho or palavra in palavras_usadas:
                continue

            encaixa = True
            for i in range(tamanho):
                if estado_atual[i] != "_" and estado_atual[i] != palavra[i]:
                    encaixa = False
                    break

            if encaixa:
                comp_normais.append(palavra)

        # se existirem frequentes compatíveis, usa só elas
        if comp_frequentes:
            lista = comp_frequentes
        else:
            lista = comp_normais

        if not lista:
            return None

        freq = self.conhecimento["frequencia_letras"]
        lista.sort(key=lambda p: sum(freq.get(l, 0) for l in p), reverse=True)

        top = lista[:3] if len(lista) >= 3 else lista

        return random.choice(top)

    def registrar_palavra(self, palavra):
        palavra = palavra.lower()

        if palavra not in self.conhecimento["palavras_conhecidas"]:
            self.conhecimento["palavras_conhecidas"].append(palavra)

        for letra in palavra:
            self.conhecimento["frequencia_letras"][letra] = (
                self.conhecimento["frequencia_letras"].get(letra, 0) + 1
            )

        salvar_conhecimento(self.conhecimento)
