class Solution:
    def solve(self, board: List[List[str]]) -> None:
        DIRECTIONS = [[0,1], [0,-1], [-1,0], [1,0]]
        ROWS, COLS = len(board), len(board[0])
        safe = set()
        q = collections.deque()

        def dfs(i, j, visited):
            visited.add((i, j))
            for dr, dc in DIRECTIONS:
                nr, nc = i+dr, j+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if board[nr][nc] == "O" and (nr, nc) not in visited:
                        safe.add((nr, nc))
                        dfs(nr, nc, visited)
            
            return

        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O":
                    if i == 0 or i+1 == ROWS or j == 0 or j+1 == COLS:
                        safe.add((i, j))
                        visited = set()
                        dfs(i, j, visited)
        
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O" and (i,j) not in safe:
                    board[i][j] = "X"
        
        return
        