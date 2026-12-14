class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        DIRECTIONS = [[0,1], [0,-1], [1,0], [-1,0]]
        ROWS, COLS = len(grid), len(grid[0])
        q = collections.deque()
        total_minutes = 0
        fresh_fruits = 0

        def bfs():
            nonlocal total_minutes, fresh_fruits
            while q:
                br, bc, time = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc, ntime = dr+br, dc+bc, time+1
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc, ntime))
                        total_minutes = max(total_minutes, ntime)
                        fresh_fruits -= 1

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    q.append((i,j, 0))
                    continue
                
                if grid[i][j] == 1:
                    fresh_fruits += 1

        bfs()
        if fresh_fruits == 0:
            return total_minutes
        else:
            return -1
