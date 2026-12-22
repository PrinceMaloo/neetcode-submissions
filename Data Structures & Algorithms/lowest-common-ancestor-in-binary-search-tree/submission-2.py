# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root:
            return root

        if root.val == p.val or root.val == q.val:
            return root
        
        p_leftsubtree = self.NodeExist(root.left, p)
        q_rightsubtree = self.NodeExist(root.right, q)

        if((p_leftsubtree and q_rightsubtree) or (not p_leftsubtree and not q_rightsubtree)):
            return root
        
        if p_leftsubtree:
            return self.lowestCommonAncestor(root.left, p, q)
        else:
            return self.lowestCommonAncestor(root.right, p, q)
        
    
    def NodeExist(self, root, n):
        if not root:
            return False
        
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if(node.val == n.val):
                return True
            
            if node.left:
                queue.append(node.left)
            
            if node.right:
                queue.append(node.right)
        
        return False
        


        