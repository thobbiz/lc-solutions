class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        rows, cols = len(grid2), len(grid2[0])
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid2[r][c] == 0:
                    continue

                grid2[r][c] = 0
                stack = [(r, c)]
                is_sub = True

                while stack:
                    x, y = stack.pop()
                    if grid1[x][y] == 0:
                        is_sub = False

                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= nx < rows and 0 <= ny < cols and grid2[nx][ny] == 1:
                            grid2[nx][ny] = 0
                            stack.append((nx, ny))

                if is_sub:
                    count += 1

        return count
