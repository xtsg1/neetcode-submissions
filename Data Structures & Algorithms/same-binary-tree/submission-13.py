# GREEN 2026-11-29 | alone, first submit, 10:46 | O(n) time, O(h) space | review ~Dec 6
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# QUESTION
# check if two trees are:
# equivalent structure
# equivalent value at each layer

# APPROACH
# so for one tree we would simply traverse: left -> right -> middle
# we would traverse both
# only one base case which is Node is None
# for structure to be equivalent base cases must match up
# then check value to match up
# the invariant at each layer is:
    # my branch nodes are already assessed equal
    # i myself am equal
    # i may return equality
# if at any point they do not hold true then early return a False


# WALKTHROUGH: check my promises
# node structure: both none is valid, both contains something - we still have to verify, uneqal early false
# recursively check lef then right, each returning t/f
# if either side false, it will fully bubble up
# if value themselves unequal false
# only when all these check are done can we return a True

# SOLVED: 10:46, only minor typo self fixed!

class Solution:

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        if p is None and q is None:
            return True
        elif p and q:  #still have to check
            pass
        else:
            return False
        
        left_eq = self.isSameTree(p=p.left, q=q.left)
        right_eq = self.isSameTree(p=p.right, q=q.right)

        if not left_eq or not right_eq:
            return False

        if p.val != q.val:
            return False
        
        return True
        


        



        