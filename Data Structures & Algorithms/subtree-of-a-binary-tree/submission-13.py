# GREEN 2026-12-01 | alone, first submit, ~22 min | next ~Dec 8
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# APPROACH
# first traverse big tree
# until we find a node with equivalent value to subroot
# then we walk from both, checking for structural and value equivalency
# early return False means we come back up and continue walking main root 
# this is because there could be other nodes of equivalent value
# two layers of recurssion
    # 1) traversing root: base case None
    # 2) on a match, traversing both for equivalency check

# RT: traversing root is O(n), checking is O(n)
# MEM: O(h) where h is height of root

# SOLVED: holy fucking shit i did it in literally one go no typos no nothing 22:10 just straight solution holy fuck

class Solution:   
    
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def eq(node: Optional[TreeNode], subnode: Optional[TreeNode]) -> bool:

            if node is None and subnode is None:
                return True
            elif (node and not subnode) or (subnode and not node):
                return False
            elif node and subnode:
                pass
            
            # invariant: at each level we must be equal and BOTH our descendents must be equal
            if node.val != subnode.val:
                return False
            elif node.val == subnode.val:
                pass
            
            left_eq = eq(node=node.left, subnode=subnode.left)
            right_eq = eq(node=node.right, subnode=subnode.right)

            if left_eq and right_eq:
                return True
            
            return False


        def goMain(node: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:

            if node is None:
                return False 
            
            # invariant: if equivalent was found at this level OR anywhere in descendents
            if node.val == subRoot.val: # candidate match
                equivalent = eq(node=node, subnode=subroot)
                if equivalent:
                    return True
            
            found_left = goMain(node=node.left, subroot=subroot)
            found_right = goMain(node=node.right, subroot=subroot)

            return found_left or found_right
        
        res = goMain(node=root, subroot=subRoot)
        return res





        