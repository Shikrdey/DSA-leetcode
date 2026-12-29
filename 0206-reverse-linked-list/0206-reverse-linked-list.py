# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        pre = None
        curr = head
        while curr:
            var = curr.next
            curr.next = pre
            pre = curr
            curr = var
        return pre
            
