class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        if self.empty():
            raise IndexError("Stack is empty")
        else:
            return self.stack[-1]

    def empty(self):
        return self.stack == []

    def size(self):
        return len(self.stack)
