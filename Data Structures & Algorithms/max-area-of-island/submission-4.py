class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        DIRECTIONS = [[0,1], [1,0], [-1, 0], [0,-1]]
        ROWS, COLS = len(grid), len(grid[0])
        max_island = 0

        def dfs(i, j):
            area = 1
            for dr, dc in DIRECTIONS:
                if dr+i >= 0 and dr+i < ROWS and dc+j >= 0 and dc+j < COLS:
                    if grid[i+dr][j+dc] == 1:
                        grid[i+dr][j+dc] = 0
                        area += dfs(i+dr, j+dc)
            
            return area
            
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    continue
                
                grid[i][j] = 0
                island_size = dfs(i, j)
                max_island = max(island_size, max_island)

        return max_island
