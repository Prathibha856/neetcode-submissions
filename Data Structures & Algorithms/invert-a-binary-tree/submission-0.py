
class Solution:
    def invertTree(self, root):
        if not root:
            return None

        # Swap left and right children
        root.left, root.right = root.right, root.left

        # Invert left and right subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
