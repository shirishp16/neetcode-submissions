# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        curr = head

        while curr is not None:
            arr.append(curr.val)
            curr = curr.next
        
        l, r = 1, len(arr) - 1
        curr = head
        counter = 0

        while l <= r:
            if counter % 2 == 0:
                curr.next.val = arr[r]
                r -= 1
            else:
                curr.next.val = arr[l]
                l += 1
            counter += 1
            curr = curr.next
            
            



        