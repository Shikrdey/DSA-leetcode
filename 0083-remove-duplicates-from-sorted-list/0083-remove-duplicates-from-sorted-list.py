# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return head
        pre = head
        curr = head.next
        while curr is not None:
            if pre.val == curr.val:
                pre.next = curr.next
            else:
                pre = curr
            curr = curr.next
        return head
        