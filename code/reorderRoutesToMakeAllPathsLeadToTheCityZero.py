class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = [[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = [False] * n
        visited[0] = True
        queue = deque([0])
        changes = 0

        while queue:
            city = queue.popleft()

            for neighbor, cost in graph[city]:
                if visited[neighbor]:
                    continue

                visited[neighbor] = True
                changes += cost
                queue.append(neighbor)

        return changes
