# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        z = ListNode(0, head)
        f = z
        l = z
        for _ in range(n):
            l = l.next
        while l.next is not None:
            l = l.next
            f = f.next
        f.next = f.next.next
        return z.next