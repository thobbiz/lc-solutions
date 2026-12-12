class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        start = "0000"
        visited = set(deadends)

        if start in visited:
            return -1
        if target == start:
            return 0

        visited.add(start)
        queue = deque([(start, 0)])

        while queue:
            lock, turns = queue.popleft()

            for i in range(4):
                digit = int(lock[i])

                for step in (1, -1):
                    new_digit = str((digit + step) % 10)
                    neighbor = lock[:i] + new_digit + lock[i + 1:]

                    if neighbor in visited:
                        continue
                    if neighbor == target:
                        return turns + 1

                    visited.add(neighbor)
                    queue.append((neighbor, turns + 1))

        return -1
