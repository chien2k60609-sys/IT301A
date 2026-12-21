from Product import Product, Node

class SingleConnectList:
    def __init__(self):
        self.head = None

    def add_first(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node

