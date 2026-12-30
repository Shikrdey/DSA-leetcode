# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head:
            return head
        tail = head 
        size = 1
        while tail.next:
            tail = tail.next
            size +=1 
        if k > size:
            k = k%size
        if k == 0 or k == size:
            return head
        curr = head
        for i in range(size - k - 1):
            curr = curr.next
        nh = curr.next
        curr.next = None
        tail.next = head
        return nh

