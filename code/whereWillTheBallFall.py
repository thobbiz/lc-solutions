class Solution:
    def findBall(self, grid: list[list[int]]) -> list[int]:
        rows, cols = len(grid), len(grid[0])
        res = []

        for start in range(cols):
            col = start

            for row in range(rows):
                direction = grid[row][col]
                nxt = col + direction

                if nxt < 0 or nxt >= cols or grid[row][nxt] != direction:
                    col = -1
                    break

                col = nxt

            res.append(col)

        return res
