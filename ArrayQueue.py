from ArrayStack import ArrayStack  # <- se o arquivo for ArrayStack.py

class ArrayQueue:
    def __init__(self, capacity):
        self.queue = []
        self.capacity = capacity

    def enfileirar(self, valor):
        if len(self.queue) < self.capacity:
            self.queue.append(valor)
        else:
            raise Exception("Queue overflow")

    def desenfileirar(self):
        if self.is_empty():
            raise Exception("Queue underflow")
        return self.queue.pop(0)

    def __len__(self):
        return len(self.queue)
    
    def is_empty(self):
        return len(self.queue) == 0
        
    def print(self):
        for i in self.queue:
            print(i)

    def inverter(self):
        pilha = ArrayStack(self.capacity)
        while not self.is_empty():
            pilha.push(self.desenfileirar())

        while not pilha.is_empty():
            self.enfileirar(pilha.pop())

    def primeiro(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            raise Exception("fila vazia")