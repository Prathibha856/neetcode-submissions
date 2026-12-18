from collections import deque

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []
        m, n = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(starts):
            reach = [[False] * n for _ in range(m)]
            q = deque()
            for r, c in starts:
                if not reach[r][c]:
                    reach[r][c] = True
                    q.append((r, c))
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n \
                            and not reach[nr][nc] \
                            and heights[nr][nc] >= heights[r][c]:
                        reach[nr][nc] = True
                        q.append((nr, nc))
            return reach

        # Pacific: top row + left column
        pacific_starts = [(0, c) for c in range(n)] + [(r, 0) for r in range(m)]
        # Atlantic: bottom row + right column
        atlantic_starts = [(m - 1, c) for c in range(n)] + [(r, n - 1) for r in range(m)]

        pacific = bfs(pacific_starts)
        atlantic = bfs(atlantic_starts)

        return [[r, c] for r in range(m) for c in range(n)
                if pacific[r][c] and atlantic[r][c]]