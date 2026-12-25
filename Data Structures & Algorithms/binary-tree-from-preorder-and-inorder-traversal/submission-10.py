# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hashmap = {val: i for i, val in enumerate(inorder)}

        def dfs(p1, p2, i1, i2):
            if(max(p1,p2,i1,i2) >= len(preorder) or min(p1,p2,i1,i2) < 0 or p2 < p1 or i2 < i1):
                return None
                     
            if p2 - p1 == 0:
                return TreeNode(preorder[p1])
            
            node = TreeNode(preorder[p1])
            index = hashmap[node.val]
            
            if index - i1 > 0 and index - 1 >= i1 :
                node.left = dfs(p1+1, p1 + index - i1,  i1, index-1)
            
            if index + 1 < len(preorder) and i2 >= index + 1:
                node.right = dfs(p1 + index - i1 + 1, p2,index + 1, i2)

            return node
        
        return dfs(0, len(preorder) - 1, 0 ,len(inorder) - 1)


        