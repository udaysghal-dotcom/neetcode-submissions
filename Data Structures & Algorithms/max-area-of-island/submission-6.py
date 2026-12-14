class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        DIRECTIONS = [[0,1], [0,-1], [1,0], [-1,0]]
        ROWS, COLS = len(grid), len(grid[0])
        max_island = 0

        def dfs(i, j):
            grid[i][j] = 0
            curr_count = 1
            for dr, dc in DIRECTIONS:
                nr, nc = i+dr, j+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                    curr_count += dfs(nr, nc) 
                
            return curr_count

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    max_island = max(dfs(i, j), max_island)
            
        return max_island
