
class Node:
    def __init__(self, key: int = -1, val: int = -1, next: 'Node' = None, prev: 'Node' = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
    
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left
        self.cache = {}
    
    def get(self, key: int) -> int:
        if key in self.cache:
            newNode = Node(key, self.cache[key].val)
            self.remove(self.cache[key]) # remove node
            self.insert(newNode) # insert node
            return self.cache[key].val
        else:
            return -1
        
        

    def put(self, key: int, value: int):
        lru = self.left.next
        #if alr in cache
        if key in self.cache:
            self.remove(self.cache[key])
        # if capacity exceeded
        newNode = Node(key, value)
        self.insert(newNode)
        if len(self.cache) > self.capacity:
            self.remove(lru)
        # if it does not exist in cache
  

    
    def insert(self, node: Node):
        tmp = self.right.prev
        tmp.next = node
        self.right.prev = node
        node.prev = tmp
        node.next = self.right
        self.cache[node.key] = node
    
    def remove(self, node: Node):
        tmpprev = node.prev
        tmpnext = node.next
        tmpprev.next = tmpnext
        tmpnext.prev = tmpprev
        del self.cache[node.key]

        
