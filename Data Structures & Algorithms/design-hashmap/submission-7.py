class Node:
    def __init__(self, pair=[0,0], next=None):
        self.pair = pair
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

class MyHashMap:

    def __init__(self):
        self.NUMBER_ELEMENTS = 10000
        self.arr = []

        for i in range(self.NUMBER_ELEMENTS):
            self.arr.append(Node())

    def hash(self, key):
        return key % self.NUMBER_ELEMENTS
        

    def put(self, key: int, value: int) -> None:
        index = self.hash(key)
        head = self.arr[index]

        while head.next:
            if head.next.pair[0] == key:
                head.next.pair[1] = value
                return
            head = head.next
        
        head.next = Node([key, value])
            


    def get(self, key: int) -> int:
        index = self.hash(key)
        head = self.arr[index]

        while head.next:
            if head.next.pair[0] == key:
                return head.next.pair[1]
            head = head.next
        return -1


    def remove(self, key: int) -> None:
        if self.get(key) == -1:
            return

        index = self.hash(key)
        head = self.arr[index]

        while head.next:
            if head.next.pair[0] == key:
                head.next = head.next.next
                return
        head = head.next

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)