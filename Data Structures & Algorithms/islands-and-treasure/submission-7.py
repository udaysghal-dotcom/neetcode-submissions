class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        DIRECTIONS = [[0,1], [0,-1], [1,0], [-1,0]]
        ROWS, COLS = len(grid), len(grid[0])
        inf = 2147483647

        q = collections.deque()
        # visited = [] * ROWS
        # for _ in range(ROWS):
        #     col = [False] * COLS
        #     visited.append(col)
        
        def bfs():
            while q:
                br, bc, step = q.popleft()
                # visited.append((br, bc))
                for dr, dc in DIRECTIONS:
                    nr, nc, nstep = dr+br, bc+dc, 1+step
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == inf:
                        grid[nr][nc] = nstep
                        q.append((nr, nc, nstep))
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append((i, j, 0))
        
        bfs()
        return