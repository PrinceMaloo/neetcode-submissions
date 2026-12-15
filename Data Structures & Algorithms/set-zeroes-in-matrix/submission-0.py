class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        col_set = set()
        row_set = set()
        rows, cols = len(matrix), len(matrix[0])

        for r in range(rows):
            for c in range(cols):
                if(matrix[r][c] == 0):
                    col_set.add(c)
                    row_set.add(r)
        

        for row in (row_set):
            matrix[row] = [0]*cols
        
        for col in (col_set):
            for r in range(rows):
                matrix[r][col] = 0
        
        
        
        