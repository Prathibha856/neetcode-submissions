# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        def dfs(node):
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                dfs(node.left)
                dfs(node.right)
        
        tokens = []
        dfs(root)
        return ",".join(tokens)
    
    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        tokens = data.split(",")
        self.idx = 0
        
        def dfs():
            token = tokens[self.idx]
            self.idx += 1
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = dfs()
            node.right = dfs()
            return node
        
        return dfs()