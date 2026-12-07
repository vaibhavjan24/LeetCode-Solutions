# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        prev=head
        if head is not None:
            cur=head.next
            while cur is not None:
                if prev.val==cur.val:
                    prev.next=cur.next
                    cur=cur.next
                else:
                    prev=prev.next
                    cur=cur.next
        
        return head