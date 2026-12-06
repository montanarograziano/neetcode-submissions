class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0])
        self.p = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                left = self.p[r][c - 1]
                above = self.p[r - 1][c]
                corner = self.p[r - 1][c - 1]
                num = matrix[r - 1][c - 1]
                self.p[r][c] = left + above - corner + num

        
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1
        point = self.p[row2][col2]
        left = self.p[row2][col1 - 1]
        above = self.p[row1 -  1][col2]
        corner = self.p[row1 - 1][col1 - 1]

        return point - left - above + corner

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)