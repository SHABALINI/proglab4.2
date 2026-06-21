class Node:#узел 
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class PythonList:
    def __init__(self):#изначально пуст
        self.head = None

    def add(self, val, to_front):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            self.head.next = self.head
            self.head.prev = self.head
        else:
            tail = self.head.prev
            tail.next = new_node
            new_node.prev = tail
            new_node.next = self.head
            self.head.prev = new_node
        
            if to_front:
                self.head = new_node

    def remove(self, val):
        if not self.head:
            return False
    
        current = self.head
        target = None
    
        # Поиск последнего вхождения
        while True:
            if current.data == val:
                target = current
            current = current.next
            if current == self.head:
                break
            
        if not target:
            return False
        
        if target.next == target:
            self.head = None
        else:
            target.prev.next = target.next
            target.next.prev = target.prev
            if target == self.head:
                self.head = target.next
            
        return True

    def get_data(self):#передаем данные main
        res = []
        if not self.head:
            return res
        
        current = self.head
        while True:
            res.append(current.data)
            current = current.next
            if current == self.head:
                break
        return res