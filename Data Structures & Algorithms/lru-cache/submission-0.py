class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next=None
        self.prev=None


class LRUCache:
    def __init__(self, capacity: int):
        self.cache={}
        self.cap = capacity
        self.left = Node(0,0)
        self.right= Node(0,0)
        self.left.next, self.right.prev = self.right, self.left

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        #whatever, insert the put info
        self.cache[key] = Node(key, value) #non exsistence,create new
        self.insert(self.cache[key])

        if len(self.cache)>self.cap:
            tmp =self.left.next
            self.remove(tmp)
            del self.cache[tmp.key]

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None

    def insert(self, node):
        node.prev, node.next = self.right.prev, self.right
        node.prev.next=node.next.prev=node

        #dummy_left:self.left. most old
        #dummy_right:self.right. most new



        
