class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        self.minElm = float('inf')

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.minElm:
            self.minElm = val
        self.minStack.append(self.minElm)

    def pop(self) -> None:
        if not self.stack:
            return None
        self.stack.pop()

        if self.minElm == self.minStack[-1]:
            self.minElm = float('inf')
            for i in self.stack:
                if i < self.minElm:
                    self.minElm = i
        self.minStack.pop()

    def top(self) -> int:
        if not self.stack:
            return None
        return self.stack[-1]

    def getMin(self) -> int:
        if not self.stack:
            return None
        return self.minStack[-1]