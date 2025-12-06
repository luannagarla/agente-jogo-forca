class Forca:
    def __init__(self, palavra, max_erros=6):
        self.palavra = palavra.lower()
        self.estado = ["_" for _ in self.palavra]
        self.tentadas = set()
        self.erros = 0
        self.max_erros = max_erros
        self.historico = []

    def acertou(self):
        return "_" not in self.estado

    def acabou(self):
        return self.acertou() or self.erros >= self.max_erros

    def tentar_letra(self, letra):
        letra = letra.lower()
        self.tentadas.add(letra)

        if letra in self.palavra:
            for i, c in enumerate(self.palavra):
                if c == letra:
                    self.estado[i] = letra
                    
            self.historico.append(("letra", letra, True))
            return True
        else:
            self.erros += 1
            self.historico.append(("letra", letra, False))
            return False

    def tentar_palavra(self, tentativa):
        if tentativa.lower() == self.palavra:
            self.estado = list(self.palavra)
            self.historico.append(("palavra", tentativa, True))
            return True
        else:
            self.erros += 1
            self.historico.append(("palavra", tentativa, False))
            return False
