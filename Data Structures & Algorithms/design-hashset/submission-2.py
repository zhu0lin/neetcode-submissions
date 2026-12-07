class Node:
    def __init__(self, data=-1, next=None):
        self.val = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

class MyHashSet:

    def __init__(self):
        self.NUM_BUCKETS = 10000
        self.arr = []

        for i in range(self.NUM_BUCKETS):
            dummyNode = Node()
            self.arr.append(dummyNode)


    def hash(self, key):
        return key % self.NUM_BUCKETS
        

    def add(self, key: int) -> None:
        
        if self.contains(key):
            return

        index = self.hash(key)
        dummyNode = self.arr[index]
        newNode = Node(key, dummyNode.next)
        dummyNode.next = newNode
         

    def remove(self, key: int) -> None:
        if not self.contains(key):
            return 

        index = self.hash(key)
        head = self.arr[index]

        while head.next.val != key:
            head = head.next

        head.next = head.next.next
        

    def contains(self, key: int) -> bool:
        index = self.hash(key)
        cursor = self.arr[index]

        while cursor:
            if cursor.val == key:
                return True
            else:
                cursor = cursor.next

        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)