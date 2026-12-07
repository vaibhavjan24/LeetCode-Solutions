# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        ptr=head
        Set=set()
        while ptr is not None:
            if ptr not in Set:
                Set.add(ptr)
                ptr=ptr.next
            else:
                return True
        return False          