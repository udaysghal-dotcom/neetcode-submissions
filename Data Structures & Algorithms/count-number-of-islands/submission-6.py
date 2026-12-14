class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [[0,1], [0,-1], [1,0], [-1,0]]
        ROWS, COLS = len(grid), len(grid[0])
        num_islands = 0

        def dfs(i, j):
            grid[i][j] = "0"

            for dr, dc in DIRECTIONS:
                nr, nc = i+dr, j+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == "1":
                    dfs(nr, nc)
            
            return
            
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    dfs(i, j)
                    num_islands += 1
                
        return num_islands
                