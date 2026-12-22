class Solution:
    def minDays(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def count_islands():
            seen = set()
            count = 0

            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == 0 or (r, c) in seen:
                        continue

                    count += 1
                    seen.add((r, c))
                    stack = [(r, c)]

                    while stack:
                        x, y = stack.pop()
                        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                            if (0 <= nx < rows and 0 <= ny < cols
                                    and grid[nx][ny] == 1 and (nx, ny) not in seen):
                                seen.add((nx, ny))
                                stack.append((nx, ny))

            return count

        if count_islands() != 1:
            return 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    grid[r][c] = 0
                    islands = count_islands()
                    grid[r][c] = 1

                    if islands != 1:
                        return 1

        return 2
