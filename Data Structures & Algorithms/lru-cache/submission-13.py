class Node:
    def __init__(self, key = 0, val=0, next= None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.h = Node()
        self.t = Node(None, None, None, self.h)
        self.h.next = self.t
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache[key].prev.next = self.cache[key].next
            self.cache[key].next.prev = self.cache[key].prev
            self.t.prev.next = Node(self.cache[key].key, self.cache[key].val, self.t, self.t.prev)
            self.t.prev = self.t.prev.next
            self.cache[key] = self.t.prev
            return self.cache[key].val
        else:
            return -1 

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.t.prev.next = Node(key, value, self.t, self.t.prev)
            self.t.prev = self.t.prev.next
            self.cache[key] = self.t.prev
        else:
            self.cache[key].prev.next = self.cache[key].next
            self.cache[key].next.prev = self.cache[key].prev
            self.t.prev.next = Node(key, value, self.t, self.t.prev)
            self.t.prev = self.t.prev.next
            self.cache[key] = self.t.prev
        
        if len(self.cache) > self.capacity:
            print(key)
            if key != self.h.next.key:
                print("pop key: ",self.h.next.key )
                self.cache.pop(self.h.next.key)
            self.h.next.next.prev = self.h
            self.h.next = self.h.next.next
        
        
