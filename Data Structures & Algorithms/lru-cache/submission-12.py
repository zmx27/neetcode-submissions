class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # map key to node

        self.left, self.right = Node(0, 0), Node(0,0) # dummy nodes
        self.left.next, self.right.prev = self.right, self.left 
        # left = lru, right = mru
    
    # helper functions remove(node) and insert(node)
    def remove(self, node):
        # remove node by connecting its prev and next nodes
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    
    def insert(self, node):
        # insert node just before right (mark as mru)
        prev = self.right.prev
        prev.next = node
        node.next = self.right
        node.prev = prev 
        self.right.prev = node 


    def get(self, key: int) -> int:
        # get key and move node to right position
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        return -1 

    def put(self, key: int, value: int) -> None:
        # update and move to right if exist
        # if exist but no capacity, evict left
        # insert at right 
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

        
