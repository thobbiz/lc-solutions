class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        if source == target:
            return 0

        stop_to_routes = defaultdict(list)
        for i, route in enumerate(routes):
            for stop in route:
                stop_to_routes[stop].append(i)

        queue = deque([(source, 0)])
        visited_stops = {source}
        visited_routes = set()

        while queue:
            stop, buses = queue.popleft()

            for r in stop_to_routes[stop]:
                if r in visited_routes:
                    continue
                visited_routes.add(r)

                for nxt in routes[r]:
                    if nxt == target:
                        return buses + 1
                    if nxt not in visited_stops:
                        visited_stops.add(nxt)
                        queue.append((nxt, buses + 1))

        return -1
