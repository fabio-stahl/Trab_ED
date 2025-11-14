import LinkedList


class LinkedStack(LinkedList):
    def push(self, valor):
        novo = self.No(valor, self._primeiro)
        self._primeiro = novo
        if self.size == 0:
            self._fim = novo
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Pilha vazia")
        valor = self._primeiro.dado
        self._primeiro = self._primeiro.prox
        self.size -= 1
        if self.size == 0:
            self._fim = None
        return valor

    def peek(self):
        if self.is_empty():
            raise Exception("Pilha vazia")
        return self._primeiro.dado
