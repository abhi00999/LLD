

class Node:
    def __init__(self, key:int, val:int):
        self.key = key
        self.val = val
        self.next: "Node" = None
        self.prev: "Node" = None
