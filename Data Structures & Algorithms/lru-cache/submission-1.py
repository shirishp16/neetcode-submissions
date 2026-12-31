class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity

        

    def get(self, key: int) -> int:
        if key in self.cache:
            tmp = self.cache[key]
            del self.cache[key]
            self.cache[key] = tmp
            
            return tmp
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            del self.cache[key]
        self.cache[key] = value

        if len(self.cache) > self.cap:
            i=0
            for k, v in self.cache.items():
                del self.cache[k]
                
                i+=1
                if i >= 1:
                    break
        

