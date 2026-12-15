class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        DIRECTIONS = [[0,1], [0,-1], [-1,0], [1,0]]
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        result = []
        
        q_pacific = collections.deque()
        q_atlantic = collections.deque()

        def bfs(q, curr_set):
            while q:
                br, bc, prev = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = dr+br, bc+dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in curr_set:
                        if heights[nr][nc] >= prev:
                            q.append((nr, nc, heights[nr][nc]))
                            curr_set.add((nr, nc))
        
        for i in range(ROWS):
            for j in range(COLS):
                if i == 0 or j == 0:
                    q_pacific.append((i, j, heights[i][j]))
                    pacific.add((i,j))
                
                if i == ROWS - 1 or j == COLS - 1:
                    q_atlantic.append((i,j, heights[i][j]))
                    atlantic.add((i,j))
        
        bfs(q_pacific, pacific)
        bfs(q_atlantic, atlantic)

        # if in both, valid
        for i in range(ROWS):
            for j in range(COLS):
                if (i,j) in pacific and (i,j) in atlantic:
                    result.append([i,j])

        return result
