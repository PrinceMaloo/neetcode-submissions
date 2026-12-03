class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])
        row_arr = []

        for r in range(rows):
            if(r % 3 == 0):
                row_arr.append(r)
        
        for x in range(9):
            hash_row = set()
            hash_col = set()
            for y in range(9):
                if(not self.helper(hash_row, board[x][y]) or not self.helper(hash_col, board[y][x])):
                    return False

        for r in row_arr:
            for c in row_arr:
                if(not self.isValid(r, r+2, c, c + 2, board)):
                    return False
        
        return True
    
    def helper(self, hash_set, val): 
        if(val in hash_set):
            return False
        elif(val == '.'):
            return True
        else:
            hash_set.add(val)
            return True

    def isValid(self, start_row, end_row, start_col, end_col, board):
        hash_set = set()

        for r in range(start_row, end_row + 1):
            for c in range(start_col, end_col + 1):
                if not self.helper(hash_set, board[r][c]):
                    return False
        
        return True

                




        