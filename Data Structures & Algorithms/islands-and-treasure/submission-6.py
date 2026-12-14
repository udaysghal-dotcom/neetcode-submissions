class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        DIRECTIONS = [[0,1], [0,-1], [1,0], [-1,0]]
        ROWS, COLS = len(grid), len(grid[0])
        inf = 2147483647
        q = collections.deque()

        visited = [] * ROWS
        for _ in range(ROWS):
            column = [False] * COLS
            visited.append(column)

        def bfs():        
            while q:
                row, col, step = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc, nstep = row+dr, col+dc, step + 1
                    if 0 <= nr < ROWS and 0 <= nc < COLS and not visited[nr][nc]:
                        if grid[nr][nc] == -1 or grid[nr][nc] == 0:
                            continue

                        grid[nr][nc] = nstep
                        q.append((nr, nc, nstep))
                        visited[nr][nc] = True
            
            return

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append((i, j, 0))
        
        bfs()          
        return
