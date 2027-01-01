class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        empty = 0
        start = (0, 0)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    empty += 1
                elif grid[r][c] == 1:
                    start = (r, c)

        def dfs(r, c, remaining):
            if not (0 <= r < rows and 0 <= c < cols):
                return 0

            if grid[r][c] == -1:
                return 0

            if grid[r][c] == 2:
                return int(remaining == 0)

            grid[r][c] = -1

            paths = (
                dfs(r + 1, c, remaining - 1)
                + dfs(r - 1, c, remaining - 1)
                + dfs(r, c + 1, remaining - 1)
                + dfs(r, c - 1, remaining - 1)
            )

            grid[r][c] = 0

            return paths

        return dfs(start[0], start[1], empty + 1)
