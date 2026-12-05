class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        n = len(bombs)
        graph = [[] for _ in range(n)]

        for i in range(n):
            xi, yi, ri = bombs[i]
            for j in range(n):
                if i == j:
                    continue
                xj, yj, _ = bombs[j]
                if (xi - xj) ** 2 + (yi - yj) ** 2 <= ri ** 2:
                    graph[i].append(j)

        def dfs(node, visited):
            visited.add(node)
            for nxt in graph[node]:
                if nxt not in visited:
                    dfs(nxt, visited)

        res = 0
        for i in range(n):
            visited = set()
            dfs(i, visited)
            res = max(res, len(visited))

        return res
