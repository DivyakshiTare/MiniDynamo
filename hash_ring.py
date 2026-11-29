
import hashlib
import bisect


def get_hash(value):
    result = hashlib.sha256(value.encode()).hexdigest()
    return int(result, 16)


class HashRing:

    def __init__(self, virtual_nodes=10):
        self.virtual_nodes = virtual_nodes
        self.ring = []
        self.nodes = {}

    def add_node(self, node):

        for i in range(self.virtual_nodes):

            virtual_node = f"{node}#{i}"
            position = get_hash(virtual_node)

            bisect.insort(self.ring, position)
            self.nodes[position] = node

    def remove_node(self, node):

        for i in range(self.virtual_nodes):

            virtual_node = f"{node}#{i}"
            position = get_hash(virtual_node)

            if position in self.nodes:
                self.ring.remove(position)
                del self.nodes[position]

    def get_node(self, key):

        if not self.ring:
            return None

        position = get_hash(key)

        index = bisect.bisect(self.ring, position)

        if index == len(self.ring):
            index = 0

        return self.nodes[self.ring[index]]
