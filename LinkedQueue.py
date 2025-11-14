import LinkedList


class LinkedQueue(LinkedList):
    def push(self, valor):
        novo = self.No(valor)
        if self.is_empty():
            self._primeiro = novo
            self._fim = novo
        else:
            self._fim.prox = novo
            self._fim = novo
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Fila vazia")
        valor = self._primeiro.dado
        self._primeiro = self._primeiro.prox
        self.size -= 1
        if self._primeiro is None:
            self._fim = None
        return valor

    def primeiro(self):
        if self.is_empty():
            raise Exception("Fila vazia")
        return self._primeiro.dado
    
    def ultimo(self):
        if self.is_empty():
            raise Exception("Fila vazia")
        return self._fim.dado
