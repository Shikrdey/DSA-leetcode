# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        left = ListNode()
        right = ListNode()
        lft = left
        rht = right
        while head:
            if head.val < x:
                lft.next = head
                lft = lft.next
            else:
                rht.next = head
                rht = rht.next
            head = head.next

        lft.next = right.next
        rht.next = None 
          
        return left.next
        
            


        
        