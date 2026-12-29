# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        l = 0
        curr = head
        ite = curr
        while head is not None:
            l+=1
            head = head.next
    
        for _ in range(l//2):
            ite = ite.next
        return ite
       

