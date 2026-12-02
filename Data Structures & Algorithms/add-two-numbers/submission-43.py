# GREEN 2026-12-02 | review, alone, 13:52 | next ~Dec 23
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# APPROACH
# reverse order means adding from ones column
# over 10 needs to be carried to next one
# its possible for lists to have different lengths
# so loop must stop when either of the two lists end
# create a new linked list to store results

# RT: O(n), MEM: O(n) new linked list

# SOLVED: feels less pretty than last time but solved in 13:52 withs ome minor hiccups

class Solution:

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        head = ListNode()
        cur = head

        carry = False
        while (l1 and l2) or carry:

            x = l1.val if l1 else 0
            y = l2.val if l2 else 0
            s = x + y

            cur.next = ListNode(val=s, next=None)
            cur = cur.next

            if carry:
                cur.val += 1
                carry = False

            if cur.val >= 10:
                cur.val -= 10
                carry = True
            
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        cur.next = l1 or l2
        
        head = head.next
        return head



        