# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# APPROACH 
# dfs down the tree
# The promise at each call
# each node reports the heights of its descendents, add its own height and forwards it up the stack
# critically add its own height to the longer of two chains
# so we should start at base case actually, base case height is 0
# then each node adds 1
# so bottom up is maybe the right call

# RT: O(n), MEM: O(h)

# SOLVED: 4:34 COLD LETS GOOOOOOOO

class Solution:

    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if root is None:
            return 0
        
        lh = self.maxDepth(root=root.left)
        rh = self.maxDepth(root=root.right)

        h = max(lh, rh) + 1
        return h


        