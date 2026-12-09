
class MyQueue:

    def __init__(self):
        self.i = []
        self.o = []

    def push(self, x: int) -> None:
        self.i.append(x)

    def pop(self) -> int:
        self.peek()
        return self.o.pop()

    def peek(self) -> int:
        if not self.o:
            while self.i:
                self.o.append(self.i.pop())

        return self.o[-1]

    def empty(self) -> bool:
        return len(self.o) == 0 and len(self.i) == 0


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna