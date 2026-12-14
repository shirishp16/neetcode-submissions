# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        fast = slow = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        mid = slow
        slow = slow.next
        mid.next = None
        prev = None

        while slow is not None:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        
        curr = head

        while prev is not None:
            temp = curr.next
            curr.next = prev
            prev = prev.next
            curr = curr.next
            curr.next = temp
            curr = temp

            
        