# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1 = []
        curr = head
        while curr:
            l1.append(curr)
            curr = curr.next
        left = 0 
        right = len(l1)-1
        while left< right:

            l1[left].next = l1[right]
            left += 1

            if left == right:
                break
            
            l1[right].next = l1[left]
            right -=1
        l1[left].next = None