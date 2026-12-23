class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])

        if k >= m + n - 2:
            return m + n - 2

        best = [[-1] * n for _ in range(m)]
        best[0][0] = k
        queue = deque([(0, 0, k)])
        steps = 0

        while queue:
            for _ in range(len(queue)):
                r, c, remaining = queue.popleft()

                if r == m - 1 and c == n - 1:
                    return steps

                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n:
                        left = remaining - grid[nr][nc]

                        if left > best[nr][nc]:
                            best[nr][nc] = left
                            queue.append((nr, nc, left))

            steps += 1

        return -1
