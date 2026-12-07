# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # k linked lists now merge all the linked lists and fix their nodes so they are all connected correctly

        # copy all the values into a list. sort that list, and make it into a linked list
        values = [] 
        
        for head in lists:
            current = head
            while current:
                values.append(current.val)
                current = current.next

        values.sort()

        dummy = ListNode()
        tail = dummy

        for value in values:
            tail.next = ListNode(value)
            tail = tail.next

        return dummy.next
        