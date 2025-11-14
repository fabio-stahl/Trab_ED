class CircularQueue:
    def __init__(self, tamanho):
        self.fila = [None] * tamanho   # fila com tamanho fixo
        self.tamanho = tamanho
        self.primeiro = -1
        self.ultimo = -1

    def is_empty(self):
        return self.primeiro == -1

    def is_full(self):
        return (self.ultimo + 1) % self.tamanho == self.primeiro

    def enfileirar(self, valor):
        if self.is_full():
            raise Exception("Fila cheia")
        if self.is_empty():
            self.primeiro = 0
            self.ultimo = 0
            self.fila[self.ultimo] = valor
        else:
            self.ultimo = (self.ultimo + 1) % self.tamanho
            self.fila[self.ultimo] = valor

    def desenfileirar(self):
        if self.is_empty():
            raise Exception("Fila vazia")
        valor = self.fila[self.primeiro]
        if self.primeiro == self.ultimo:
            # Fila fica vazia
            self.primeiro = -1
            self.ultimo = -1
        else:
            self.primeiro = (self.primeiro + 1) % self.tamanho
        return valor

    def __str__(self):
        if self.is_empty():
            return "Fila vazia"
        elementos = []
        i = self.primeiro
        while True:
            elementos.append(str(self.fila[i]))
            if i == self.ultimo:
                break
            i = (i + 1) % self.tamanho
        return " <- ".join(elementos)
