class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix) , len(matrix[0])
        
        for r in range(rows//2):
            for c in range(cols):
                matrix[r][c], matrix[rows - r - 1][c] = matrix[rows - r - 1][c], matrix[r][c]
            
        for r in range(rows):
            for c in range(r+1):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
