# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        def _count(head):
            temp=head
            count=0
            while temp is not None:
                count=count+1
                temp=temp.next
            return count
        n1=_count(headA)
        n2=_count(headB)
        p1=headA
        p2=headB
        if n1>n2:
            for i in range(n1-n2):
                p1=p1.next
        elif n1<n2:
            for i in range(n2-n1):
                p2=p2.next
        while p1!=p2:
            p1=p1.next
            p2=p2.next
        return p1