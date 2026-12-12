class Node:
    def __init__(self, k, v):
        self.k, self.v = k, v
        self.freq = 1
        self.prev, self.next = None, None

class LList:
    def __init__(self):
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def __len__(self): return self.size
    
    def add_node(self, node: Node):
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node
        self.size += 1

    def pop(self, node):
        prev, next = node.prev, node.next
        prev.next = next
        next.prev = prev
        self.size -= 1

    def pop_left(self):
        if len(self) == 0: return
        node = self.left.next
        self.pop(node)
        return node

class LFUCache:

    def __init__(self, capacity: int):
        from collections import defaultdict
        self.cap = capacity
        self.lfu_cnt = 0
        self.node_map = {} # key -> node
        self.list_map = defaultdict(LList) # freq -> LL


    def counter(self, node):
        count = node.freq
        self.list_map[count].pop(node)

        if count == self.lfu_cnt and len(self.list_map[count]) == 0:
            self.lfu_cnt += 1

        node.freq += 1
        self.list_map[node.freq].add_node(node)

    def get(self, key: int) -> int:
        if key not in self.node_map: return -1
        node = self.node_map[key]
        self.counter(node)
        return node.v

   
    def put(self, key: int, value: int) -> None:
        if self.cap == 0: return

        if key in self.node_map:
            node = self.node_map[key]
            node.v= value
            self.counter(node)
            return

        if len(self.node_map) == self.cap:
            node = self.list_map[self.lfu_cnt].pop_left()
            self.node_map.pop(node.k)

        node = Node(key, value)
        self.node_map[key] = node
        self.list_map[1].add_node(node)
        self.lfu_cnt = 1
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)