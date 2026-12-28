class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visit = [[False]*cols for i in range(rows)]
        cnt = 0

        def dfs(r, c):
            if(min(r,c) < 0 or r == rows or c == cols or visit[r][c] or grid[r][c] == '0'):
                return 0
            
            visit[r][c] = True
            neighbours = [[0,-1], [0,1], [1,0], [-1,0]]

            for dr,dc in neighbours:
                nr, nc = r + dr, c + dc
                dfs(nr, nc)
            
            return 1
        
        for i in range(rows):
            for j in range(cols):
                cnt += dfs(i,j)
            
        return cnt

