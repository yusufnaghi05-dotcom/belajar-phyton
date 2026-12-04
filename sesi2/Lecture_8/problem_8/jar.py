class Jar:
    def __init__(self, capacity=12):
        if type(capacity) is not int or capacity < 0:
            raise ValueError 
        self._capacity = capacity
        self._size = 0
    def __str__(self):
        cookies = "🍪" * self._size
        return cookies

    def deposit(self, n):
        if type(n) is not int or self._size + n > self._capacity or n < 0:
            raise ValueError
        
        self._size = self.size + n

    def withdraw(self, n):
        if type(n) is not int or n > self._size or n < 0:
            raise ValueError
        
        self._size = self._size - n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
        
