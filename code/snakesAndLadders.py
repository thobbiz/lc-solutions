class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        target = n * n

        def position(square):
            row, col = divmod(square - 1, n)
            if row % 2 == 1:
                col = n - 1 - col
            return n - 1 - row, col

        queue = deque([(1, 0)])
        visited = {1}

        while queue:
            square, moves = queue.popleft()

            for next_square in range(square + 1, min(square + 6, target) + 1):
                row, col = position(next_square)
                destination = board[row][col]
                if destination == -1:
                    destination = next_square

                if destination == target:
                    return moves + 1

                if destination not in visited:
                    visited.add(destination)
                    queue.append((destination, moves + 1))

        return -1
