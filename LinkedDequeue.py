import LinkedList


class LinkedDequeue(LinkedList):
    def add_first(self, valor):
        novo = self.No(valor)
        if self.is_empty():
            self._primeiro = novo
            self._fim = novo
        else:
            novo.prox = self._primeiro
            self._primeiro = novo
        self.size += 1

    def add_last(self, valor):
        novo = self.No(valor)
        if self.is_empty():
            self._primeiro = novo
            self._fim = novo
        else:
            self._fim.prox = novo
            self._fim = novo
        self.size += 1

    def delete_primeiro(self):
        if self.is_empty():
            raise Exception("Dequeue vazio")
        valor = self._primeiro.dado
        self._primeiro = self._primeiro.prox
        self.size -= 1
        if self.size == 0:
            self._fim = None
        return valor

    def delete_last(self):
        if self.is_empty():
            raise Exception("Dequeue vazio")
        if self._primeiro == self._fim:
            valor = self._fim.dado
            self._primeiro = None
            self._fim = None
        else:
            atual = self._primeiro
            while atual.prox != self._fim:
                atual = atual.prox
            valor = self._fim.dado
            atual.prox = None
            self._fim = atual
        self.size -= 1
        return valor

    def concatenar(self, outra):
        if self.is_empty():
            self._primeiro = outra._primeiro
            self._fim = outra._fim
        elif not outra.is_empty():
            self._fim.prox = outra._primeiro
            self._fim = outra._fim
        self.size += outra.size
