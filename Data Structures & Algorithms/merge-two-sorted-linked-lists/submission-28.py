# GREEN 2026-12-03 | 7-day review, 6:36, alone, first submit; cur.next = list1 or list2, returns head.next (both Nov 18 nits fixed) | complexity: O(n+m) time, O(1) space (relinks nodes, only the dummy is new), not O(n) | next ~Dec 24
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# APPROACH

# to merge sorted list and in sorted order
# keep a pointer for each list
# always compare the two values
# only the smaller element gets repointed to the larger of the two and the smaller pointer moves on
# init head as an empty Node
# always compare l1 vs l2 and jump the pointer to the smaller of the two while moving them forward
# at the end collect whatever is leftover

# RT: O(n) 
# MEM: O(n) stored a merged list

## sovled: omg i solved it in 6:36

class Solution:

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:


        head = ListNode()
        cur = head

        while list1 and list2:

            if list1.val <= list2.val:
                cur.next = list1
                list1 = list1.next
            elif list2.val < list1.val:
                cur.next = list2
                list2 = list2.next
            cur = cur.next
        
        cur.next = list1 or list2
        head = head.next
        return head

        