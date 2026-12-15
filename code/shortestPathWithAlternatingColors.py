class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        graph = [[[] for _ in range(n)], [[] for _ in range(n)]]  # 0 = red, 1 = blue
        for u, v in redEdges:
            graph[0][u].append(v)
        for u, v in blueEdges:
            graph[1][u].append(v)

        answer = [-1] * n
        answer[0] = 0

        queue = deque([(0, 0, 0), (0, 1, 0)])  # (node, last color, distance)
        visited = {(0, 0), (0, 1)}

        while queue:
            node, color, dist = queue.popleft()
            nxt = 1 - color

            for neighbor in graph[nxt][node]:
                if (neighbor, nxt) in visited:
                    continue
                visited.add((neighbor, nxt))
                queue.append((neighbor, nxt, dist + 1))
                if answer[neighbor] == -1:
                    answer[neighbor] = dist + 1

        return answer