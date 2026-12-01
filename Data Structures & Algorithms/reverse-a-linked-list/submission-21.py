# GREEN 2026-12-01 | 7-day review, 13 min | next ~Dec 22
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# APPROACH
# head is at first element
# use a 'prev' variable to record the element prior to head, init at None
# swap the heads direction to point to None
# 'tail' to store head's next element
# so 3 pointers are needed

# RT: O(n)
# MEM: O(1)

# solved 13m: the temp variable shfiting around hard to think about got it working fine but is ther a cleaner way?

class Solution:

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None

        while head is not None:
            tail = head.next
            head.next = prev
            prev = head
            head = tail
        
        head = prev
        return head
        

        