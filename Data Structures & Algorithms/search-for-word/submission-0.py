from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board or not board[0]:
            return False
        
        rows, cols = len(board), len(board[0])
        
        def dfs(r, c, k):
            # If we've matched all characters, we found the word
            if k == len(word):
                return True
            # Out of bounds or character mismatch
            if (r < 0 or r >= rows or c < 0 or c >= cols 
                    or board[r][c] != word[k]):
                return False
            
            # Mark current cell as visited
            temp = board[r][c]
            board[r][c] = '#'
            
            # Explore all 4 directions
            found = (dfs(r + 1, c, k + 1) or
                     dfs(r - 1, c, k + 1) or
                     dfs(r, c + 1, k + 1) or
                     dfs(r, c - 1, k + 1))
            
            # Restore the cell (backtrack)
            board[r][c] = temp
            return found
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        
        return False