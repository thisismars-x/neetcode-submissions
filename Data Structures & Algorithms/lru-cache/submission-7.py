class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.used = 0
        self.cap = capacity

    def get(self, key: int) -> int:
        if not key in self.cache: return -1
        value = self.cache.pop(key)
        self.cache[key] = value
        return value

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.cache.pop(key)
            self.used -= 1
        elif self.used == self.cap:
            self.cache.pop(next(iter(self.cache)))
            self.used -= 1

        self.cache[key] = value
        self.used += 1