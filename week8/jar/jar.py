class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Invalid capacity")
        self._capacity = capacity
        self.n = 0

    def __str__(self):
        return f"{self.n * '🍪'}"

    def deposit(self, n):
        if self.n + n > self.capacity:
            raise ValueError("Cookies overflowing, too much number of cookies.")
        self.n += n

    def withdraw(self, n):
        if self.n < n:
            raise ValueError("Not enough cookies in the jar.")
        self.n -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self.n
