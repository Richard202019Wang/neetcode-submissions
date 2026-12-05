class LRUCache:
    class LinkNode():
        def __init__(self, val, next, prev):
            self.val = val
            self.next = next
            self.prev = prev

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head, self.tail = self.LinkNode(0, None, None), self.LinkNode(0, None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = defaultdict(tuple)

    def push(self, key, val):
        temp = self.tail.prev
        cur_node = self.LinkNode(key, None, None)
        cur_node.next = self.tail
        self.tail.prev = cur_node
        cur_node.prev = temp
        temp.next = cur_node
        self.cache[key] = (val, cur_node)

    def remove(self, key):
        temp = self.cache[key][1].prev
        temp.next = self.cache[key][1].next
        self.cache[key][1].next.prev = temp
        del self.cache[key]

    def pop(self):
        to_remove = self.head.next.val
        temp = self.head.next.next
        temp.prev = self.head
        self.head.next = temp
        del self.cache[to_remove]

    def get(self, key: int) -> int:
        if key in self.cache:
            val = self.cache[key][0]
            self.remove(key)
            self.push(key, val)
            return self.cache[key][0]
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(key)
        
        self.push(key, value)
        if len(self.cache) > self.capacity:
            self.pop()
        
