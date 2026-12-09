# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        def counter(head):
            count=0
            while head is not None:
                count+=1
                head=head.next
            return count
        target=counter(head)-n+1
        p1=head
        if target==1:
            head=head.next
            return head
        for i in range(1,target-1):
            p1=p1.next
        p2=p1
        p1=p1.next
        p2.next=p1.next
        return head