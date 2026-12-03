class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: list[int], informTime: list[int]) -> int:
        subordinates = defaultdict(list)
        for emp, mgr in enumerate(manager):
            if mgr != -1:
                subordinates[mgr].append(emp)

        res = 0
        stack = [(headID, 0)]

        while stack:
            emp, time = stack.pop()
            res = max(res, time)
            for sub in subordinates[emp]:
                stack.append((sub, time + informTime[emp]))

        return res
