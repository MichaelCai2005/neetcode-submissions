class ListNode:
    def __init__(self, val: int):
        self.val = val
        self.next = None

class MyLinkedList:
    # Initialization: Create a dummy head node and set size to 0.
    def __init__(self):
        
        self.head = None
        self.size = 0

    # get(index): If the index is out of bounds, return -1. Otherwise, start from the node after the dummy head and traverse index times, then return the value.
    def get(self, index: int) -> int:
        # check if head is None, if so return -1 
        if index < 0 or index >= self.size:
            return -1
        p = self.head

        for i in range(index):
            p = p.next
        return p.val
        

    def addAtHead(self, val: int) -> None:
        # create new Node
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        new_node = ListNode(val)

        if self.head is None:
            self.head = new_node
        else:
            p = self.head
            while p.next is not None:
                p = p.next
            p.next = new_node
        
        self.size += 1    

    # addAtIndex(index, val): If index is greater than size, do nothing. Otherwise, traverse to the node just before the target position, insert the new node by adjusting pointers, and increment size.
    def addAtIndex(self, index: int, val: int) -> None:
        # Valid insertion indexes are 0 through self.size
        if index < 0 or index > self.size:
            return

        new_node = ListNode(val)

        # Inserting at the beginning
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            self.size += 1
            return

        # Find the node immediately before the insertion position
        p = self.head
        for _ in range(index - 1):
            p = p.next

        # Insert new_node between p and p.next
        new_node.next = p.next
        p.next = new_node

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        # Delete the index-th node in the linked list, if the index is valid.
        if index < 0 or index >= self.size:
            return
        
        if index == 0:
            self.head = self.head.next
            self.size -= 1
            return
        
        p = self.head
        for i in range(index - 1):
            p = p.next
        
        p.next = p.next.next
        self.size -= 1
        return

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)