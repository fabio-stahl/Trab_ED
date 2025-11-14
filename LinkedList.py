class LinkedList:
    class No:
        def __init__(self, dado, prox=None):
            self.dado = dado
            self.prox = prox

    def __init__(self):
        self._primeiro = None
        self._fim = None
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def add_last(self, valor):
        novo = self.No(valor)
        if self.is_empty():
            self._primeiro = novo
            self._fim = novo
        else:
            self._fim.prox = novo
            self._fim = novo
        self.size += 1

    def show(self):
        atual = self._primeiro
        elementos = []
        while atual:
            elementos.append(str(atual.dado))
            atual = atual.prox
        print(" → ".join(elementos))

    # Método recursivo para inverter a lista
    def inverter_recursivo(self):
        def _inverter(node):
            if node is None or node.prox is None:
                return node
            novo_head = _inverter(node.prox)
            node.prox.prox = node
            node.prox = None
            return novo_head

        self._fim = self._primeiro  # após inverter, o primeiro vira o último
        self._primeiro = _inverter(self._primeiro)
