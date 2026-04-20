class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Invalid number.")
        self._capacity = capacity
        self.number = 0

    def __str__(self):
        return "🍪" * self.number

    def deposit(self, n):
        if not isinstance(n, int) or n < 0 or self.number + n > self._capacity:
            raise ValueError("Invalid number.")
        self.number += n

    def withdraw(self, n):
        if not isinstance(n, int) or n < 0 or self.number - n < 0:
            raise ValueError("Invalid number.")
        self.number -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self.number
