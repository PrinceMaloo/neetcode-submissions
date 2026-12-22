# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        def dfs(root, left_tree):
            if not root:
                return [True, float("inf"), -float("inf")]
            
            left_result = dfs(root.left, True)
            right_result = dfs(root.right, False)
            result_min, result_max = min(root.val, left_result[1], right_result[1]), max(root.val, left_result[2], right_result[2])
            result = [True, result_min, result_max]

            if (not left_result[0] or not right_result[0] or left_result[2] >= root.val or right_result[1] <= root.val):
                result[0] = False

            return result

        left_res = dfs(root.left, True)
        right_res = dfs(root.right, False)
        if left_res[0] and right_res[0] and left_res[2] < root.val and right_res[1] > root.val:
            return True
        else:
            return False

            

            

            