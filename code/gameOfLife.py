class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                live = -(board[r][c] & 1)

                for i in range(max(0, r - 1), min(rows, r + 2)):
                    for j in range(max(0, c - 1), min(cols, c + 2)):
                        live += board[i][j] & 1

                if live == 3 or (live == 2 and board[r][c] & 1):
                    board[r][c] |= 2

        for r in range(rows):
            for c in range(cols):
                board[r][c] >>= 1
