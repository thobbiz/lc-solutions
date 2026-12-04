class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        parent = {}

        def find(x):
            if parent.setdefault(x, x) != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            parent[find(a)] = find(b)

        for r, c in stones:
            union(r, ~c)

        return len(stones) - len({find(x) for x in parent})
