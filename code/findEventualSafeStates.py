class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n = len(graph)
        reverse = [[] for _ in range(n)]
        out_degree = [0] * n

        for u in range(n):
            out_degree[u] = len(graph[u])
            for v in graph[u]:
                reverse[v].append(u)

        queue = deque(i for i in range(n) if out_degree[i] == 0)
        safe = [False] * n

        while queue:
            node = queue.popleft()
            safe[node] = True
            for prev in reverse[node]:
                out_degree[prev] -= 1
                if out_degree[prev] == 0:
                    queue.append(prev)

        return [i for i in range(n) if safe[i]]
