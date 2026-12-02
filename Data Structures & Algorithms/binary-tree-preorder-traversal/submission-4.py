# GREEN 2026-12-02 | review, 6:43 | next ~Dec 23
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# APPROACH
# preorder traversal means what exactly?
# this means do the node before branches
# base case is Node is None
# list can be provided to method, append in place

# RT: O(n), MEM: O(h)

# solved: 6:43

class Solution:

    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:


        def go(node: Optional[TreeNode], res: List) -> None:

            if node is None:
                return None
            
            res.append(node.val)  #preorder means node first
            go(node=node.left, res=res)
            go(node=node.right, res=res)

            return None
        
        res = []
        go(node=root, res=res)
        return res


        