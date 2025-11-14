class ArrayStack:

    def __init__(self,capacity):
        self.capacity = capacity
        self.stack = []


    def push(self,valor):
        if len(self.stack) < self.capacity:
            self.stack.append(valor)
        else:
            raise Exception("stack overflow")
        
    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            raise Exception("Stack underflow")
        
    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False
    
    def len(self):
        return len(self.stack)
    
    def transfer(self):
        new = ArrayStack(self.capacity)

        while not self.is_empty():
            new.push(self.pop())

        return new
    
    def top(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            raise Exception("Stack is empty")
        
    def remove_all(self):
        while not self.is_empty():
            self.pop()

    def print_stack(self):
        for item in self.stack:
            print(item)


        
        
    