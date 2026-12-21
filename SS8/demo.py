class Product:
    def __init__(self, proId, proName, price):
        self.proName = proName
        self.price = price

# Định nghĩa node cho danh sách liên kết đơn
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class DNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

