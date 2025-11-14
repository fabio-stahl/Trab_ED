class DoublyLinkedBase:
    class _Node:
        __slots__ = '_element', '_prev', '_next'

        def __init__(self, element, prev, next):
            self._element = element
            self._prev = prev
            self._next = next

    def __init__(self):
        # Cria sentinelas
        self._header = self._Node(None, None, None)
        self._trailer = self._Node(None, None, None)
        self._header._next = self._trailer
        self._trailer._prev = self._header
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def contarNos(self):
        return self._size

    
    def add_first(self, element):
        """Insere um nó logo após o header."""
        new_node = self._Node(element, self._header, self._header._next)
        self._header._next._prev = new_node
        self._header._next = new_node
        self._size += 1

     #Implemente uma fun ̧c ̃ao que conta o n ́umero de n ́os em uma lista circularmente encadeada.
    def add_last(self, element):
        """Insere um nó logo antes do trailer."""
        new_node = self._Node(element, self._trailer._prev, self._trailer)
        self._trailer._prev._next = new_node
        self._trailer._prev = new_node
        self._size += 1

    
    def show(self):
        atual = self._header._next
        elementos = []
        while atual != self._trailer:
            elementos.append(str(atual._element))
            atual = atual._next
        print(" ↔ ".join(elementos))
    
    def remover_duplicados(self):
        vistos = set()
        atual = self._header.next

        while atual != self._trailer:
            if atual.element in vistos:
                # remove o nó atual
                atual.prev.next = atual.next
                atual.next.prev = atual.prev
                self._size -= 1
                # avançar para o próximo
                atual = atual.next
            else:
                vistos.add(atual.element)
                atual = atual.next

    def reverse(self):
        atual = self._header
        while atual is not None:
            # troca prev e next
            atual._prev, atual._next = atual._next, atual._prev
            atual = atual._prev  # depois da troca, prev aponta para o próximo nó original

        # troca header e trailer
        self._header, self._trailer = self._trailer, self._header
