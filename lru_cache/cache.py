
# get(4):
# [{4:5}, {1:2}, {2:3}]

# map<int,int> mp;
# dict

# []
from node import Node

class Cache:

    _dict = {}
    _head = Node(None, None)
    _tail = Node(None, None)

    def __init__(self, capacity: int):
        self._head.next = self._tail
        self._tail.prev = self._head
    
    def add_node(self, new_node: Node):
        temp = self._head.next
        new_node.next = temp
        new_node.prev = self._head
        self._head.next = new_node
        temp.prev = new_node
    
    def delete_node(self, del_node: Node):
        delprev = del_node.prev
        delnext = del_node.next
        delprev.next = delnext
        delnext.prev = delprev

    def set_cache(self, key: str, value: str):
        if self._dict.get(key):
            ...

    def get_value(self, key: str):       
        ...
        