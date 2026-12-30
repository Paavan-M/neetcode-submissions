# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length =0 
        curr = head
        while curr:
            curr = curr.next
            length += 1
        if length == n:
            return head.next
        ptr = head
        for i in range(length-n-1):
            ptr = ptr.next
        ptr.next= ptr.next.next
        return head
        
