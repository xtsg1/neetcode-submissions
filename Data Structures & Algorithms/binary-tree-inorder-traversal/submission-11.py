# GREEN 2026-12-04 | 7-day review, alone, 4:04 | next ~Dec 25
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# APPROACH
# return a list of INORDER (left first traversal)
# recursive method
# takes list as an input and modifies in place
# invariant (promise at each layer of call stack)
# left first, then self, then right
# empty return, res list is modified in place
# base case is node is None

# RT: O(n), MEM: O(h) where h is height of tree (recursiv call stack)

# SOLVED: 4:04


class Solution:
    
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        def go(node: Optional[TreeNode], res: List) -> None:

            if node is None:
                return None
            
            # inorder: left > self > right
            go(node=node.left, res=res)
            res.append(node.val)
            go(node=node.right, res=res)

            return None
        
        res = []
        go(node=root, res=res)
        return res
            
        