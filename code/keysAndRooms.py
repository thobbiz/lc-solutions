class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = set()

        def dfs(key: int):
            # add room to visited
            visited.add(key)
            # if we have visited all rooms return True
            if len(visited) == n:
                return True

            for k in rooms[key]:
                if k in visited:
                    continue
                if dfs(k):
                    return True
            return False

        return dfs(0)
