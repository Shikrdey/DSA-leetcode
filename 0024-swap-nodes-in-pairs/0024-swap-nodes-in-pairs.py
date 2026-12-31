# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        curr = ListNode(0, head)
        pre = curr
        while pre.next and pre.next.next:
            first = pre.next
            last = first.next

            first.next = last.next
            last.next = first
            pre.next = last

            pre = first

        return curr.next
            

            