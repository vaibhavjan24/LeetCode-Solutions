# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 is not None and list2 is not None:
            if list1.val>list2.val:
                newHead=ListNode(list2.val)
                list2=list2.next
            elif list2.val>list1.val:
                newHead=ListNode(list1.val)
                list1=list1.next
            else:
                newHead=ListNode(list1.val)
                list1=list1.next
            ptr=newHead

            while list1 is not None and list2 is not None:
                if list1.val<list2.val:
                    ptr.next=ListNode(list1.val)
                    list1=list1.next
                    ptr=ptr.next
                elif list1.val>list2.val:
                    ptr.next=ListNode(list2.val)
                    list2=list2.next
                    ptr=ptr.next
                else:
                    ptr.next=ListNode(list1.val)
                    list1=list1.next
                    ptr=ptr.next

            if list2 is None:
                while list1 is not None:
                    ptr.next=ListNode(list1.val)
                    ptr=ptr.next
                    list1=list1.next
            elif list1 is None:
                while list2 is not None:
                    ptr.next=ListNode(list2.val)
                    ptr=ptr.next
                    list2=list2.next
            return newHead
        elif list1 is None and list2 is not None:
            return list2
        elif list2 is None and list1 is not None:
            return list1
        else:
            return None