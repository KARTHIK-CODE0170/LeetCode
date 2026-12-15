# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        h1,h2 = list1, list2
        x = ListNode()
        temp = x
        # if not h1:
        #     return h2
        # if not h2:
        #     return h1
        while h1 and h2:
            ans = ListNode()
            if h1.val <= h2.val:
                ans.val = h1.val
                h1 = h1.next
                temp.next = ans
                temp = temp.next
            else:
                ans.val = h2.val 
                h2 = h2.next
                temp.next = ans
                temp = temp.next
        if h1:
            temp.next = h1
        if h2:
            temp.next = h2
        return x.next