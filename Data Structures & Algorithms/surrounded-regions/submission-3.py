class Solution:
    def mark_safe(self, board: list[list[str]], r: int, c: int, char: str) -> None:
        rows, cols = len(board), len(board[0])
        q = deque([(r, c)])
        board[r][c] = char

        while q:
            cr, cc = q.popleft()
            for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    board[nr][nc] = char
                    q.append((nr, nc))

    def solve(self, board: list[list[str]]) -> None:
        if not board or not board[0]:
            return
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                if (r in (0, rows - 1) or c in (0, cols - 1)) and board[r][c] == "O":
                    self.mark_safe(board, r, c, "B")

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "B":
                    board[r][c] = "O"
