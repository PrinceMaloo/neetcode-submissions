class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        rows, cols = len(matrix) , len(matrix[0])
        result = [[0]*cols for i in range(rows)]

        for r in range(rows):
            for c in range(cols):
                result[c][cols - r - 1] = matrix[r][c]
        
        for r in range(rows):
            for c in range(cols):
                matrix[r][c] = result[r][c]
            
        return None