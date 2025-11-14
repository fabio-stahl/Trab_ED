class Dequeue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.dequeue = []

    def add_first(self, valor):
        if len(self.dequeue) == self.capacity:
            raise Exception("Deque overflow")
        self.dequeue.insert(0, valor)

    def add_last(self, valor):
        if len(self.dequeue) == self.capacity:
            raise Exception("Deque overflow")
        self.dequeue.append(valor)

    def delete_first(self):
        if self.is_empty():
            raise Exception("Deque vazio")
        return self.dequeue.pop(0)

    def delete_last(self):
        if self.is_empty():
            raise Exception("Deque vazio")
        return self.dequeue.pop()

    def primeiro(self):
        if self.is_empty():
            raise Exception("Deque vazio")
        return self.dequeue[0]

    def ultimo(self):
        if self.is_empty():
            raise Exception("Deque vazio")
        return self.dequeue[-1]

    def is_empty(self):
        return len(self.dequeue) == 0

    def __len__(self):
        return len(self.dequeue)
