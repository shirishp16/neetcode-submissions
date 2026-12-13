# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head

        while curr is not None:
            curr = curr.next
            length += 1
        
        node = length - n
        curr = head
        counter = 1

        while curr.next is not None:
            if node == 0:
                return head.next
            elif counter == node:
                curr.next = curr.next.next
                return head
            
            curr = curr.next
            counter += 1

        
