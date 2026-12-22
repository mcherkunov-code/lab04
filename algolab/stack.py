class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise IndexError("Стек пуст")

        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("Стек пуст")

        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)
