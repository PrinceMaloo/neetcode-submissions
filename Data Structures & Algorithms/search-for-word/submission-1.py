class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def dfs(r, c, index):
            if index >= len(word):
                return True

            if min(r, c) < 0 or r >= rows or c >= cols or (r,c) in visit or board[r][c] != word[index]:
                return False
            
            visit.add((r,c))
            neighbours = [[0,-1], [0,1], [1,0], [-1,0]]
            for dr, dc in neighbours:
                nr, nc = r + dr, c + dc
                if(dfs(nr,nc, index + 1)):
                    return True
            
            visit.remove((r,c))
            return False
        
        for i in range(rows):
            for j in range(cols):
                visit = set()
                if(dfs(i,j,0)):
                    return True
                
        return False
                
            

            

        