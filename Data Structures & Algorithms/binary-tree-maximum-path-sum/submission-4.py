# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = float("-inf")
        def dfs(root):
            nonlocal result
            if not root:
                return 0
            
            out = root.val
            left_val, right_val = dfs(root.left), dfs(root.right)
            out = max(out, out + left_val, out + right_val)
            result = max(result, left_val + right_val + root.val, out)
            return out
        
        dfs(root)
        return result

