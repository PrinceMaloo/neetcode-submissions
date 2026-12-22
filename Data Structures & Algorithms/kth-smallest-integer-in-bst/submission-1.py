# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        result = []
        def inorder(root):
            if not root or len(result) == k:
                return

            inorder(root.left)
            if len(result) == k:
                return 
            result.append(root.val)
            inorder(root.right)
        
        inorder(root)
        return result.pop()