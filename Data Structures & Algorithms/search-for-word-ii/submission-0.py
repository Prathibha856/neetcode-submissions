class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None   # the complete word if this node ends a word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Step 1: Build Trie
        root = TrieNode()
        for word in words:
            node = root
            for ch in word:
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.word = word

        m, n = len(board), len(board[0])
        result = []

        # Step 2: DFS from each cell
        def dfs(r, c, node):
            ch = board[r][c]
            if ch not in node.children:
                return

            next_node = node.children[ch]

            # Found a word
            if next_node.word is not None:
                result.append(next_node.word)
                next_node.word = None   # prune: don't find it again

            # Mark cell as visited
            board[r][c] = '#'

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] != '#':
                    dfs(nr, nc, next_node)

            # Restore cell
            board[r][c] = ch

            # Optional: prune empty Trie branches
            if not next_node.children:
                del node.children[ch]

        for r in range(m):
            for c in range(n):
                dfs(r, c, root)

        return result