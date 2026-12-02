class MyHashMap:

    def __init__(self):
        self.hash = []

    def put(self, key: int, value: int) -> None:
        conf = 0 
        for i in self.hash:
            if i[0] == key:
                i[1] = value
                conf = 1
                return 
        if conf == 0:
            self.hash.append([key, value])
            
    def get(self, key: int) -> int:
        for i in self.hash:
            if i[0] == key:
                return i[1]
        return -1 

    def remove(self, key: int) -> None:
        for i in self.hash:
            if i[0] == key:
                self.hash.remove(i)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)