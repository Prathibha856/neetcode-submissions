# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float('-inf')
        
        def dfs(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            
            # Only take a branch if it contributes positively
            left_gain = max(0, dfs(node.left))
            right_gain = max(0, dfs(node.right))
            
            # Path that bends at this node (candidate for global answer)
            self.best = max(self.best, node.val + left_gain + right_gain)
            
            # Path that can be extended upward (choose one branch only)
            return node.val + max(left_gain, right_gain)
        
        dfs(root)
        return self.best