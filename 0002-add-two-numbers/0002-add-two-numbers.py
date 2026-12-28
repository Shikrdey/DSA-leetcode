# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        num1, num2 = [],[]
        ll1, ll2 = l1, l2
        while ll1 is not None:
            num1.insert(0, str(ll1.val))
            ll1 = ll1.next
        while ll2 is not None:
            num2.insert(0, str(ll2.val))
            ll2 = ll2.next
        res = int("".join(num1)) + int("".join(num2))
        l = str(res)[::-1]

        fin = ListNode()
        curr = fin
        for i in range(len(l)):
            curr.next = ListNode(int(l[i]))
            curr = curr.next
        return fin.next

