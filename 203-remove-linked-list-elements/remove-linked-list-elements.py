# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head is not None:
            if head.next is not None:
                p1=head.next
                p2=head
                while p1 is not None:
                    if p1.val==val:
                        p2.next=p1.next
                        p1=p1.next
                    else:
                        p1=p1.next
                        p2=p2.next
                if head.val==val:
                    head=head.next
            else:
                if head.val==val:
                    return None
        return head