class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        d = []
        for i in range(n):
            z = []
            for r in range(n - 1, -1, -1):  # fix: go backwards
                z.append(matrix[r][i])      # fix: use column, not row
            d.append(z)
        matrix[:] = d   # fix: write result back into original