class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        rows, cols = len(grid), len(grid[0])
        keys = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "@":
                    start = (r, c, 0)
                elif grid[r][c].islower():
                    keys += 1

        target = (1 << keys) - 1
        queue = deque([start])
        visited = {start}
        steps = 0

        while queue:
            for _ in range(len(queue)):
                r, c, mask = queue.popleft()

                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc

                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue

                    cell = grid[nr][nc]
                    if cell == "#":
                        continue
                    if cell.isupper() and not mask & (1 << (ord(cell) - ord("A"))):
                        continue

                    new_mask = mask
                    if cell.islower():
                        new_mask |= 1 << (ord(cell) - ord("a"))

                    if new_mask == target:
                        return steps + 1

                    state = (nr, nc, new_mask)
                    if state not in visited:
                        visited.add(state)
                        queue.append(state)

            steps += 1

        return -1
