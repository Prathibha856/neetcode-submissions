
class Solution:
    def isSubtree(self, root, subRoot):
        
        # If subRoot is empty, it is a subtree
        if not subRoot:
            return True

        # If root is empty but subRoot is not
        if not root:
            return False

        # Check whether both trees are identical
        if self.isSameTree(root, subRoot):
            return True

        # Search in left and right subtrees
        return (self.isSubtree(root.left, subRoot) or
                self.isSubtree(root.right, subRoot))

    def isSameTree(self, p, q):
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))
