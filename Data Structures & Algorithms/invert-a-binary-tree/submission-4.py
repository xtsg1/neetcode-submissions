# GREEN 2026-12-05 | alone, first submit, 6:30 | next ~Dec 26
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# APPROACH
# invert means every left and right node will flip
# recursive function
# base case: Node is None
# if both sides are none we can invert and it doesn't change the solution
# so the invariant promise at every layer of call stack
# is we must reassign left and right nodes simultaneously
# thats it i believe
# simply return the root
# the leaves must flip before the branches

# SOLVED: 6:30


class Solution:

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def flip(node: Optional[TreeNode]):

            if node is None:
                return None
            
            flip(node=node.left)   #leaves before branches
            flip(node=node.right)
            node.left, node.right = node.right, node.left #flip
        
        flip(root) 
        return root




        