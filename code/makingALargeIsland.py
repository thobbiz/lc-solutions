class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        sizes = {}
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c, idx):
            grid[r][c] = idx
            count = 1
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 1:
                    count += dfs(nr, nc, idx)
            return count

        idx = 2
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    sizes[idx] = dfs(r, c, idx)
                    idx += 1

        best = max(sizes.values(), default=0)

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    seen = set()
                    for dr, dc in dirs:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] > 1:
                            seen.add(grid[nr][nc])
                    best = max(best, 1 + sum(sizes[i] for i in seen))

        return best
